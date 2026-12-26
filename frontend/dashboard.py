
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import json
import os
import plotly.express as px

from backend.device_profile import get_device_profile


# =====================================================
# 1. CONFIGURATION
# =====================================================

ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

st.set_page_config(
    page_title="DICTO Security Operations Center",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. DATA LOADING
# =====================================================

def load_events():

    records = []
    path = os.path.join(ROOT, "logs", "events.json")

    if os.path.exists(path):

        try:
            with open(path, "r", encoding="utf-8") as file:

                for line in file:

                    if line.strip():

                        try:
                            records.append(json.loads(line))
                        except json.JSONDecodeError:
                            continue

        except OSError:
            pass

    return records


def load_json(folder, filename, default=None):

    if default is None:
        default = []

    path = os.path.join(ROOT, folder, filename)

    if not os.path.exists(path):
        return default

    try:

        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        return default


events = load_events()

alerts = load_json("logs", "alerts.json", [])

responses = load_json(
    "logs", "response_actions.json", []
)

evaluation = load_json(
    "data", "evaluation_report.json", {}
)

device = get_device_profile()

if not isinstance(alerts, list):
    alerts = []

if not isinstance(responses, list):
    responses = []

if not isinstance(evaluation, dict):
    evaluation = {}

event_df = pd.DataFrame(events)
alert_df = pd.DataFrame(alerts)
response_df = pd.DataFrame(responses)


# =====================================================
# 3. PROFESSIONAL SOC THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #070B16;
    color: #E6EDF7;
}

.main .block-container {
    max-width: 1550px;
    padding-top: 24px;
    padding-bottom: 40px;
}

[data-testid="stSidebar"] {
    background-color: #0D1729;
    border-right: 1px solid #233650;
}

[data-testid="stSidebar"] h1 {
    color: #42D9FF;
}

h1, h2, h3 {
    color: #EAF3FF !important;
}

p, label {
    color: #B8C8E0;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #192D50,
        #101B36
    );
    border: 1px solid #304875;
    border-radius: 13px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #45D9FF;
    font-size: 30px;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #B8C8E0;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #101D38;
    border: 1px solid #304875;
    border-radius: 13px;
}

.stButton button {
    background-color: #143B65;
    color: white;
    border: 1px solid #318AC0;
    border-radius: 8px;
}

.stButton button:hover {
    background-color: #1A5F91;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #30436B;
    border-radius: 10px;
}

hr {
    border-color: #293C63;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. HELPER FUNCTIONS
# =====================================================

def metric_card(title, value, description):

    with st.container(border=True):

        st.metric(
            label=title,
            value=value
        )

        st.caption(description)


def count_response(action):

    return sum(
        1 for item in responses
        if item.get("response_action") == action
    )


# =====================================================
# 5. ADVANCED 3D EARTH GLOBE
# =====================================================

def render_global_globe(height=700):

    html_code = r"""
<!DOCTYPE html>
<html>
<head>

<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: #020714;
    font-family: Arial, sans-serif;
}

#globe-container {
    position: relative;
    width: 100%;
    height: 100%;
    overflow: hidden;

    background:
        radial-gradient(
            ellipse at center,
            #10294D 0%,
            #071529 55%,
            #020714 100%
        );
}

#globe-canvas {
    display: block;
    width: 100%;
    height: 100%;
    cursor: grab;
    touch-action: none;
}

#globe-canvas:active {
    cursor: grabbing;
}

#loading {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    color: #60D9FF;
    font-size: 13px;
    letter-spacing: 2px;
    pointer-events: none;
    text-align: center;
}

#legend {
    position: absolute;
    top: 20px;
    left: 16px;
    z-index: 5;

    background: rgba(5, 15, 34, 0.86);

    border: 1px solid rgba(80, 160, 230, 0.40);

    border-radius: 12px;

    padding: 14px;

    min-width: 135px;

    color: #EAF5FF;

    backdrop-filter: blur(8px);

    pointer-events: none;
}

.legend-title {
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 13px;
    letter-spacing: 1px;
}

.legend-row {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 11px;
    margin: 12px 0;
    color: #D9E8F8;
}

.dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: inline-block;
}

.red {
    background: #FF405E;
    box-shadow: 0 0 10px #FF405E;
}

.yellow {
    background: #FFD452;
    box-shadow: 0 0 10px #FFD452;
}

.cyan {
    background: #38DBFF;
    box-shadow: 0 0 10px #38DBFF;
}

.green {
    background: #42EFA6;
    box-shadow: 0 0 10px #42EFA6;
}

#top-controls {
    position: absolute;
    top: 17px;
    right: 15px;
    z-index: 5;

    display: flex;
    align-items: center;
    gap: 7px;
}

#live-status {
    color: #52F2B2;
    background: rgba(5, 38, 38, 0.9);
    border: 1px solid #277C69;
    border-radius: 20px;
    padding: 8px 11px;
    font-size: 10px;
    letter-spacing: 1px;
}

.control-button {
    background: rgba(14, 40, 75, 0.95);
    border: 1px solid #338FCD;
    color: #DDF5FF;
    border-radius: 8px;
    padding: 8px 11px;
    cursor: pointer;
    font-size: 10px;
}

.control-button:hover {
    background: #14578A;
}

#tooltip {
    position: absolute;
    display: none;
    z-index: 8;
    pointer-events: none;

    background: rgba(4, 17, 39, 0.96);
    color: white;
    border: 1px solid #40BFFF;
    padding: 9px 12px;
    border-radius: 8px;
    font-size: 11px;
    line-height: 1.6;
}

#hint {
    position: absolute;
    left: 50%;
    bottom: 15px;
    transform: translateX(-50%);
    color: #A5BAD4;
    font-size: 10px;
    letter-spacing: 1px;
    white-space: nowrap;
    pointer-events: none;
}

</style>

</head>

<body>

<div id="globe-container">

    <canvas id="globe-canvas"></canvas>

    <div id="loading">
        INITIALIZING DICTO GLOBAL EARTH...
    </div>

    <div id="legend">

        <div class="legend-title">
            GLOBAL ACTIVITY
        </div>

        <div class="legend-row">
            <span class="dot red"></span>
            High Risk
        </div>

        <div class="legend-row">
            <span class="dot yellow"></span>
            Medium Risk
        </div>

        <div class="legend-row">
            <span class="dot cyan"></span>
            Low Risk
        </div>

        <div class="legend-row">
            <span class="dot green"></span>
            Protected Demo
        </div>

    </div>

    <div id="top-controls">

        <span id="live-status">
            ● DEMO VISUALIZATION
        </span>

        <button class="control-button"
            id="rotation-button">
            PAUSE
        </button>

        <button class="control-button"
            id="reset-button">
            RESET
        </button>

    </div>

    <div id="tooltip"></div>

    <div id="hint">
        DRAG TO ROTATE &nbsp; | &nbsp;
        SCROLL TO ZOOM &nbsp; | &nbsp;
        AUTOMATIC 360° ROTATION
    </div>

</div>


<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<script>

(function() {

    const container =
        document.getElementById("globe-container");

    const canvas =
        document.getElementById("globe-canvas");

    const loading =
        document.getElementById("loading");

    const tooltip =
        document.getElementById("tooltip");

    const rotationButton =
        document.getElementById("rotation-button");

    if (!window.THREE) {

        loading.innerText =
            "3D ENGINE UNAVAILABLE - CHECK INTERNET";

        return;
    }


    // =====================================
    // SCENE AND CAMERA
    // =====================================

    const scene = new THREE.Scene();

    scene.background = new THREE.Color(0x020714);

    const camera = new THREE.PerspectiveCamera(
        40,
        container.clientWidth / container.clientHeight,
        0.1,
        100
    );

    camera.position.set(0, 0, 3.55);


    // =====================================
    // RENDERER
    // =====================================

    const renderer = new THREE.WebGLRenderer({

        canvas: canvas,

        antialias: true,

        alpha: false

    });

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio || 1, 2)
    );

    renderer.setSize(
        container.clientWidth,
        container.clientHeight
    );

    renderer.outputEncoding = THREE.sRGBEncoding;

    // Prevent excessive white highlights.

    renderer.toneMapping = THREE.NoToneMapping;


    // =====================================
    // BALANCED LIGHTING
    // =====================================

    // Broad, even illumination instead of a
    // powerful point light on one part of Earth.

    scene.add(

        new THREE.AmbientLight(
            0xD5E8FF,
            0.85
        )

    );

    const hemisphere = new THREE.HemisphereLight(
        0xB9DFFF,
        0x18253A,
        0.55
    );

    scene.add(hemisphere);

    const sunlight = new THREE.DirectionalLight(
        0xFFFFFF,
        0.48
    );

    sunlight.position.set(-4, 2, 5);

    scene.add(sunlight);


    // Blue fill light is placed behind Earth
    // so that it does not create a white hotspot.

    const blueLight = new THREE.PointLight(
        0x168BFF,
        0.55,
        8
    );

    blueLight.position.set(3, -1, -4);

    scene.add(blueLight);


    // =====================================
    // BACKGROUND STARS
    // =====================================

    const starPositions = [];

    for (let i = 0; i < 900; i++) {

        const x = (Math.random() - 0.5) * 18;

        const y = (Math.random() - 0.5) * 12;

        const z = (Math.random() - 0.5) * 14;

        if (Math.sqrt(x*x + y*y + z*z) > 2.5) {

            starPositions.push(x, y, z);

        }

    }

    const starGeometry = new THREE.BufferGeometry();

    starGeometry.setAttribute(
        "position",
        new THREE.Float32BufferAttribute(
            starPositions,
            3
        )
    );

    const stars = new THREE.Points(

        starGeometry,

        new THREE.PointsMaterial({

            color: 0x9DCFFF,

            size: 0.017,

            transparent: true,

            opacity: 0.75

        })

    );

    scene.add(stars);


    // =====================================
    // EARTH GROUP
    // =====================================

    const globe = new THREE.Group();

    globe.rotation.y = -0.35;

    scene.add(globe);


    // =====================================
    // EARTH SURFACE
    // =====================================

    const earthGeometry = new THREE.SphereGeometry(
        1,
        128,
        128
    );

    const earthMaterial = new THREE.MeshPhongMaterial({

        color: 0xFFFFFF,

        shininess: 2,

        specular: 0x101820,

        emissive: 0x071A35,

        emissiveIntensity: 0.07

    });

    const earth = new THREE.Mesh(
        earthGeometry,
        earthMaterial
    );

    globe.add(earth);


    // =====================================
    // COLOURFUL EARTH TEXTURE
    // =====================================

    const textureLoader = new THREE.TextureLoader();

    textureLoader.setCrossOrigin("anonymous");

    textureLoader.load(

        "https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg",

        function(texture) {

            texture.encoding = THREE.sRGBEncoding;

            texture.anisotropy =
                renderer.capabilities.getMaxAnisotropy();

            earth.material.map = texture;

            earth.material.color.set(0xFFFFFF);

            // Use a dark specular colour and almost
            // no shininess to avoid a white patch.

            earth.material.specular.set(0x101820);

            earth.material.shininess = 2;

            earth.material.needsUpdate = true;

            loading.style.display = "none";

        },

        undefined,

        function(error) {

            console.error("Earth texture error:", error);

            loading.innerText =
                "EARTH TEXTURE UNAVAILABLE - CHECK INTERNET";

        }

    );


    // =====================================
    // ATMOSPHERIC BLUE GLOW
    // =====================================

    const atmosphere = new THREE.Mesh(

        new THREE.SphereGeometry(
            1.045,
            96,
            96
        ),

        new THREE.MeshBasicMaterial({

            color: 0x168CFF,

            side: THREE.BackSide,

            transparent: true,

            opacity: 0.20,

            blending: THREE.AdditiveBlending,

            depthWrite: false

        })

    );

    globe.add(atmosphere);


    const outerGlow = new THREE.Mesh(

        new THREE.SphereGeometry(
            1.085,
            64,
            64
        ),

        new THREE.MeshBasicMaterial({

            color: 0x249CFF,

            side: THREE.BackSide,

            transparent: true,

            opacity: 0.065,

            blending: THREE.AdditiveBlending,

            depthWrite: false

        })

    );

    globe.add(outerGlow);


    // =====================================
    // LATITUDE AND LONGITUDE GRID
    // =====================================

    function getPosition(lat, lon, radius) {

        const latitude =
            THREE.MathUtils.degToRad(lat);

        const longitude =
            THREE.MathUtils.degToRad(lon);

        return new THREE.Vector3(

            -radius *
            Math.cos(latitude) *
            Math.cos(longitude),

            radius * Math.sin(latitude),

            radius *
            Math.cos(latitude) *
            Math.sin(longitude)

        );

    }


    function createGridLine(points) {

        const geometry =
            new THREE.BufferGeometry().setFromPoints(points);

        const material = new THREE.LineBasicMaterial({

            color: 0x9ADFFF,

            transparent: true,

            opacity: 0.17,

            depthWrite: false

        });

        globe.add(
            new THREE.Line(geometry, material)
        );

    }


    for (
        let latitude = -75;
        latitude <= 75;
        latitude += 15
    ) {

        const points = [];

        for (
            let longitude = -180;
            longitude <= 180;
            longitude += 2
        ) {

            points.push(
                getPosition(latitude, longitude, 1.003)
            );

        }

        createGridLine(points);

    }


    for (
        let longitude = -180;
        longitude < 180;
        longitude += 15
    ) {

        const points = [];

        for (
            let latitude = -90;
            latitude <= 90;
            latitude += 2
        ) {

            points.push(
                getPosition(latitude, longitude, 1.003)
            );

        }

        createGridLine(points);

    }


    // =====================================
    // SIMULATED ACTIVITY MARKERS
    // =====================================

    const threatPoints = [

        {
            name: "North America Demo",
            latitude: 38,
            longitude: -97,
            risk: "HIGH",
            color: 0xFF405E
        },

        {
            name: "Europe Demo",
            latitude: 51,
            longitude: 10,
            risk: "HIGH",
            color: 0xFF405E
        },

        {
            name: "East Asia Demo",
            latitude: 35,
            longitude: 105,
            risk: "MEDIUM",
            color: 0xFFD452
        },

        {
            name: "South Asia Demo",
            latitude: 15,
            longitude: 78,
            risk: "HIGH",
            color: 0xFF405E
        },

        {
            name: "South America Demo",
            latitude: -23,
            longitude: -46,
            risk: "LOW",
            color: 0x38DBFF
        },

        {
            name: "Africa Demo",
            latitude: 0,
            longitude: 25,
            risk: "MEDIUM",
            color: 0xFFD452
        },

        {
            name: "Australia Demo",
            latitude: -30,
            longitude: 140,
            risk: "LOW",
            color: 0x38DBFF
        },

        {
            name: "India Demo",
            latitude: 13,
            longitude: 80,
            risk: "MEDIUM",
            color: 0xFFD452
        },

        {
            name: "Japan Demo",
            latitude: 36,
            longitude: 138,
            risk: "LOW",
            color: 0x38DBFF
        },

        {
            name: "Pacific Demo",
            latitude: 10,
            longitude: -150,
            risk: "PROTECTED",
            color: 0x42EFA6
        },

        {
            name: "South Africa Demo",
            latitude: -29,
            longitude: 24,
            risk: "PROTECTED",
            color: 0x42EFA6
        },

        {
            name: "United Kingdom Demo",
            latitude: 54,
            longitude: -2,
            risk: "MEDIUM",
            color: 0xFFD452
        }

    ];


    const markerObjects = [];

    const clickableMarkers = [];


    threatPoints.forEach(function(point) {

        const position = getPosition(
            point.latitude,
            point.longitude,
            1.012
        );


        // Bright central dot.

        const marker = new THREE.Mesh(

            new THREE.SphereGeometry(
                0.013,
                16,
                16
            ),

            new THREE.MeshBasicMaterial({

                color: point.color,

                toneMapped: false

            })

        );

        marker.position.copy(position);

        marker.userData = point;

        globe.add(marker);


        // Soft outer glow.

        const glow = new THREE.Mesh(

            new THREE.SphereGeometry(
                0.038,
                16,
                16
            ),

            new THREE.MeshBasicMaterial({

                color: point.color,

                transparent: true,

                opacity: 0.25,

                blending: THREE.AdditiveBlending,

                depthWrite: false,

                toneMapped: false

            })

        );

        glow.position.copy(
            position.clone().multiplyScalar(1.004)
        );

        globe.add(glow);


        // Pulsing ring.

        const ring = new THREE.Mesh(

            new THREE.RingGeometry(
                0.018,
                0.027,
                36
            ),

            new THREE.MeshBasicMaterial({

                color: point.color,

                transparent: true,

                opacity: 0.55,

                side: THREE.DoubleSide,

                blending: THREE.AdditiveBlending,

                depthWrite: false,

                toneMapped: false

            })

        );

        const normal = position.clone().normalize();

        ring.position.copy(
            normal.clone().multiplyScalar(1.014)
        );

        ring.quaternion.setFromUnitVectors(

            new THREE.Vector3(0, 0, 1),

            normal

        );

        globe.add(ring);


        markerObjects.push({

            ring: ring,

            glow: glow,

            phase: Math.random() * 6.28

        });

        clickableMarkers.push(marker);

    });


    // =====================================
    // HOVER TOOLTIP
    // =====================================

    const raycaster = new THREE.Raycaster();

    const mouse = new THREE.Vector2();

    let dragging = false;

    canvas.addEventListener(

        "pointermove",

        function(event) {

            if (dragging) return;

            const rect = canvas.getBoundingClientRect();

            mouse.x =
                ((event.clientX - rect.left) / rect.width) * 2 - 1;

            mouse.y =
                -((event.clientY - rect.top) / rect.height) * 2 + 1;

            raycaster.setFromCamera(mouse, camera);

            const intersects = raycaster.intersectObjects(
                clickableMarkers
            );

            if (intersects.length > 0) {

                const point = intersects[0].object.userData;

                tooltip.style.display = "block";

                tooltip.style.left =
                    Math.min(
                        event.clientX - rect.left + 12,
                        rect.width - 190
                    ) + "px";

                tooltip.style.top =
                    Math.max(
                        55,
                        event.clientY - rect.top - 35
                    ) + "px";

                tooltip.textContent =
                    point.name +
                    " | Risk: " +
                    point.risk +
                    " | SIMULATED";

            }

            else {

                tooltip.style.display = "none";

            }

        }

    );


    // =====================================
    // MOUSE DRAG ROTATION
    // =====================================

    let previousX = 0;

    let previousY = 0;

    let autoRotate = true;

    canvas.addEventListener(

        "pointerdown",

        function(event) {

            dragging = true;

            previousX = event.clientX;

            previousY = event.clientY;

            canvas.setPointerCapture(event.pointerId);

            tooltip.style.display = "none";

        }

    );


    canvas.addEventListener(

        "pointermove",

        function(event) {

            if (!dragging) return;

            const dx = event.clientX - previousX;

            const dy = event.clientY - previousY;

            globe.rotation.y += dx * 0.005;

            globe.rotation.x += dy * 0.003;

            globe.rotation.x = Math.max(

                -0.75,

                Math.min(
                    0.75,
                    globe.rotation.x
                )

            );

            previousX = event.clientX;

            previousY = event.clientY;

        }

    );


    function stopDragging() {

        dragging = false;

    }

    canvas.addEventListener("pointerup", stopDragging);

    canvas.addEventListener("pointercancel", stopDragging);

    canvas.addEventListener("lostpointercapture", stopDragging);


    // =====================================
    // MOUSE WHEEL ZOOM
    // =====================================

    canvas.addEventListener(

        "wheel",

        function(event) {

            event.preventDefault();

            camera.position.z += event.deltaY * 0.002;

            camera.position.z = Math.max(

                2.15,

                Math.min(
                    5.5,
                    camera.position.z
                )

            );

        },

        { passive: false }

    );


    // =====================================
    // PAUSE / RESUME
    // =====================================

    rotationButton.addEventListener(

        "click",

        function() {

            autoRotate = !autoRotate;

            rotationButton.innerText =
                autoRotate ? "PAUSE" : "RESUME";

        }

    );


    // =====================================
    // RESET GLOBE
    // =====================================

    document.getElementById(
        "reset-button"
    ).addEventListener(

        "click",

        function() {

            globe.rotation.set(0, -0.35, 0);

            camera.position.set(0, 0, 3.55);

            autoRotate = true;

            rotationButton.innerText = "PAUSE";

        }

    );


    // =====================================
    // RESPONSIVE RESIZE
    // =====================================

    function resizeGlobe() {

        const width = container.clientWidth;

        const height = container.clientHeight;

        camera.aspect = width / height;

        camera.updateProjectionMatrix();

        renderer.setSize(width, height);

    }

    window.addEventListener("resize", resizeGlobe);

    if (window.ResizeObserver) {

        const observer = new ResizeObserver(resizeGlobe);

        observer.observe(container);

    }


    // =====================================
    // CONTINUOUS ROTATION AND PULSING
    // =====================================

    const clock = new THREE.Clock();

    function animate() {

        requestAnimationFrame(animate);

        const elapsed = clock.getElapsedTime();

        const delta = Math.min(
            clock.getDelta(),
            0.05
        );

        // Smooth automatic rotation.

        if (autoRotate && !dragging) {

            globe.rotation.y += 0.20 * delta;

        }

        // Pulsing coloured threat indicators.

        markerObjects.forEach(function(item) {

            const wave = (
                Math.sin(elapsed * 2.8 + item.phase) + 1
            ) / 2;

            item.ring.scale.setScalar(
                0.8 + wave * 1.2
            );

            item.ring.material.opacity =
                0.25 + wave * 0.60;

            item.glow.scale.setScalar(
                0.85 + wave * 0.65
            );

        });

        stars.rotation.y += 0.00003;

        renderer.render(scene, camera);

    }

    animate();

})();

</script>

</body>
</html>
"""

    components.html(
        html_code,
        height=height,
        scrolling=False
    )


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# 🌐 DICTO")

    st.caption("SECURITY OPERATIONS CENTER")

    st.divider()

    page = st.radio(

        "MAIN NAVIGATION",

        [
            "Overview",
            "Global Threat Map",
            "Event Monitoring",
            "Threat Alerts",
            "Response Center",
            "ML Analytics",
            "Device Profile"
        ]

    )

    st.divider()

    st.subheader("SYSTEM STATUS")

    st.success("Dashboard Online")

    st.info("Local Simulation Mode")

    if st.button(
        "↻ REFRESH DATA",
        width="stretch"
    ):

        st.rerun()

    st.divider()

    st.caption("DICTO SECURITY PLATFORM")

    st.caption("ACADEMIC PROJECT 2026–2027")


# =====================================================
# 7. COMMON HEADER
# =====================================================

header_left, header_right = st.columns([5, 1])

with header_left:

    st.title("DICTO Security Operations Center")

    st.caption(
        "Adaptive Virtual Device Deception System | "
        "Global Security Monitoring"
    )

with header_right:

    st.success("SYSTEM ONLINE")

st.divider()


# =====================================================
# 8. OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.subheader("SECURITY OVERVIEW")

    total_events = len(events)

    total_alerts = len(alerts)

    high_alerts = sum(
        1 for item in alerts
        if item.get("risk_level") == "HIGH"
    )

    normal_events = sum(
        1 for item in events
        if item.get("event_type") == "normal_access"
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "TOTAL EVENTS",
            total_events,
            "Recorded security events"
        )

    with c2:
        metric_card(
            "TOTAL ALERTS",
            total_alerts,
            "Generated security alerts"
        )

    with c3:
        metric_card(
            "HIGH RISK",
            high_alerts,
            "High-risk alerts"
        )

    with c4:
        metric_card(
            "NORMAL EVENTS",
            normal_events,
            "Normal simulated events"
        )

    st.divider()

    st.subheader("THREAT ANALYTICS")

    left, right = st.columns(2)

    with left:

        if not event_df.empty:

            counts = (
                event_df["event_type"]
                .fillna("unknown")
                .value_counts()
                .reset_index()
            )

            counts.columns = [
                "Event Type",
                "Count"
            ]

            fig = px.bar(
                counts,
                x="Event Type",
                y="Count",
                color="Event Type",
                template="plotly_dark",
                title="EVENT DISTRIBUTION"
            )

            fig.update_layout(
                paper_bgcolor="#101D32",
                plot_bgcolor="#101D32",
                font_color="#E6EDF7",
                showlegend=False
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        else:

            st.info("No events available.")

    with right:

        if not alert_df.empty:

            risks = (
                alert_df["risk_level"]
                .value_counts()
                .reset_index()
            )

            risks.columns = [
                "Risk Level",
                "Count"
            ]

            fig = px.pie(
                risks,
                names="Risk Level",
                values="Count",
                hole=0.58,
                template="plotly_dark",
                title="RISK DISTRIBUTION",
                color="Risk Level",
                color_discrete_map={
                    "LOW": "#42EFA6",
                    "MEDIUM": "#FFD452",
                    "HIGH": "#FF405E"
                }
            )

            fig.update_layout(
                paper_bgcolor="#101D32",
                font_color="#E6EDF7"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        else:

            st.info("No risk records.")

    st.divider()

    st.subheader("🌎 GLOBAL EARTH MONITORING")

    render_global_globe(650)

    st.caption(
        "Colourful 3D Earth with simulated threat indicators."
    )

    st.divider()

    st.subheader("RECENT SECURITY EVENTS")

    if not event_df.empty:

        st.dataframe(
            event_df.tail(10).iloc[::-1],
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No event records.")

    st.subheader("LATEST SECURITY ALERTS")

    if not alert_df.empty:

        st.dataframe(
            alert_df.tail(5).iloc[::-1],
            width="stretch",
            hide_index=True
        )

    else:

        st.success("No alerts recorded.")


# =====================================================
# 9. GLOBAL THREAT MAP
# =====================================================

elif page == "Global Threat Map":

    st.subheader("GLOBAL THREAT INTELLIGENCE")

    st.caption(
        "Colourful 3D rotating Earth visualization"
    )

    with st.container(border=True):

        render_global_globe(730)

    st.divider()

    st.subheader("THREAT LEGEND")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(
            "HIGH RISK",
            "RED",
            "Simulated suspicious activity"
        )

    with c2:

        metric_card(
            "MEDIUM RISK",
            "YELLOW",
            "Simulated monitoring activity"
        )

    with c3:

        metric_card(
            "LOW RISK",
            "CYAN",
            "Simulated low-risk activity"
        )

    with c4:

        metric_card(
            "PROTECTED DEMO",
            "GREEN",
            "Illustrative protected marker"
        )

    st.warning(
        "The geographical markers are synthetic demonstrations. "
        "They do not identify real hackers or actual attack origins."
    )


# =====================================================
# 10. EVENT MONITORING
# =====================================================

elif page == "Event Monitoring":

    st.subheader("SECURITY EVENT EXPLORER")

    if not event_df.empty:

        options = [
            "All Events"
        ] + sorted(
            event_df["event_type"]
            .dropna()
            .unique()
            .tolist()
        )

        selected = st.selectbox(
            "EVENT CATEGORY",
            options
        )

        keyword = st.text_input(
            "SEARCH EVENT DESCRIPTION"
        )

        filtered = event_df.copy()

        if selected != "All Events":

            filtered = filtered[
                filtered["event_type"] == selected
            ]

        if keyword:

            filtered = filtered[
                filtered["description"]
                .astype(str)
                .str.contains(
                    keyword,
                    case=False,
                    na=False
                )
            ]

        st.metric(
            "MATCHING EVENTS",
            len(filtered)
        )

        st.dataframe(
            filtered,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "DOWNLOAD EVENTS CSV",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name="dicto_events.csv",
            mime="text/csv"
        )

    else:

        st.info("No security events found.")


# =====================================================
# 11. THREAT ALERTS
# =====================================================

elif page == "Threat Alerts":

    st.subheader("SECURITY ALERT CENTER")

    if not alert_df.empty:

        c1, c2 = st.columns(2)

        with c1:

            metric_card(
                "TOTAL ALERTS",
                len(alerts),
                "Recorded security alerts"
            )

        with c2:

            metric_card(
                "HIGH RISK",
                sum(
                    1 for item in alerts
                    if item.get("risk_level") == "HIGH"
                ),
                "High-risk notifications"
            )

        selected = st.selectbox(
            "FILTER BY RISK",
            ["ALL", "HIGH", "MEDIUM", "LOW"]
        )

        filtered = alert_df.copy()

        if selected != "ALL":

            filtered = filtered[
                filtered["risk_level"] == selected
            ]

        st.dataframe(
            filtered,
            width="stretch",
            hide_index=True
        )

    else:

        st.success("No security alerts.")


# =====================================================
# 12. RESPONSE CENTER
# =====================================================

elif page == "Response Center":

    st.subheader("RESPONSE MANAGEMENT CENTER")

    if not response_df.empty:

        c1, c2, c3 = st.columns(3)

        with c1:

            metric_card(
                "ALLOW",
                count_response("ALLOW"),
                "Low-risk events"
            )

        with c2:

            metric_card(
                "MONITOR",
                count_response("MONITOR"),
                "Medium-risk events"
            )

        with c3:

            metric_card(
                "ISOLATION RECOMMENDED",
                count_response("ISOLATION_RECOMMENDED"),
                "High-risk events"
            )

        st.divider()

        st.dataframe(
            response_df,
            width="stretch",
            hide_index=True
        )

        st.warning(
            "SIMULATION ONLY: These are response recommendations. "
            "No actual device isolation is performed."
        )

    else:

        st.info("No response records available.")


# =====================================================
# 13. MACHINE LEARNING ANALYTICS
# =====================================================

elif page == "ML Analytics":

    st.subheader("RANDOM FOREST PERFORMANCE")

    if evaluation:

        c1, c2, c3 = st.columns(3)

        with c1:

            metric_card(
                "ACCURACY",
                str(evaluation.get("accuracy", 0)) + "%",
                "Synthetic test data"
            )

        with c2:

            metric_card(
                "PRECISION",
                str(evaluation.get("precision", 0)) + "%",
                "Prediction precision"
            )

        with c3:

            metric_card(
                "RECALL",
                str(evaluation.get("recall", 0)) + "%",
                "Prediction recall"
            )

        c4, c5, c6 = st.columns(3)

        with c4:

            metric_card(
                "F1 SCORE",
                str(evaluation.get("f1_score", 0)) + "%",
                "Harmonic mean"
            )

        with c5:

            metric_card(
                "FALSE POSITIVE RATE",
                str(evaluation.get("false_positive_rate", 0)) + "%",
                "False positive ratio"
            )

        with c6:

            metric_card(
                "DETECTION LATENCY",
                str(
                    evaluation.get(
                        "average_prediction_latency_ms", 0
                    )
                ) + " ms",
                "Average prediction time"
            )

        st.divider()

        matrix = pd.DataFrame({

            "Measurement": [
                "True Positive",
                "True Negative",
                "False Positive",
                "False Negative"
            ],

            "Count": [
                evaluation.get("true_positives", 0),
                evaluation.get("true_negatives", 0),
                evaluation.get("false_positives", 0),
                evaluation.get("false_negatives", 0)
            ]

        })

        st.subheader("CONFUSION MATRIX")

        st.dataframe(
            matrix,
            width="stretch",
            hide_index=True
        )

        st.warning(
            "Metrics use synthetic training data. "
            "They do not establish real-world detection performance."
        )

    else:

        st.warning(
            "Evaluation report not found. "
            "Run python models\\evaluation.py first."
        )


# =====================================================
# 14. DEVICE PROFILE
# =====================================================

elif page == "Device Profile":

    st.subheader("LOCAL DEVICE IDENTIFICATION")

    c1, c2 = st.columns(2)

    with c1:

        metric_card(
            "OPERATING SYSTEM",
            device.get("operating_system", "Unknown"),
            "Detected OS"
        )

        metric_card(
            "ARCHITECTURE",
            device.get("architecture", "Unknown"),
            "System architecture"
        )

    with c2:

        metric_card(
            "DEVICE NAME",
            device.get("device_name", "Unknown"),
            "Local computer"
        )

        metric_card(
            "OS VERSION",
            device.get("os_version", "Unknown"),
            "Operating system version"
        )

    st.divider()

    st.subheader("HARDWARE DETAILS")

    st.write(
        "Processor:",
        device.get("processor", "Unknown")
    )

    st.info(
        "DICTO currently displays basic information from this local computer."
    )


# =====================================================
# 15. FOOTER
# =====================================================

st.divider()

st.caption(
    "DICTO | Adaptive Virtual Device Deception System | "
    "Local Simulated Security Monitoring"
)
