
import platform
import uuid

def get_device_profile():
    device_id = str(uuid.uuid4())[:8]

    profile = {
        "device_id": device_id,
        "device_name": platform.node(),
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor()
    }

    return profile

if __name__ == "__main__":
    device = get_device_profile()

    print("DICTO DEVICE PROFILE")
    print("--------------------")

    for key, value in device.items():
        print(key, ":", value)
