

\# DICTO

\## Adaptive Virtual Device Deception System for Cyber Attack Detection and Isolation



\### Project Overview



DICTO is a simulated security monitoring system that combines device profiling, rule-based detection, Random Forest machine learning, fuzzy logic risk assessment and deception resources.



The system analyses simulated security events, assigns risk levels and generates recommended response actions.



\### Main Objectives



\- Identify basic local device information.

\- Record simulated security events.

\- Detect suspicious events using predefined rules.

\- Classify events using a Random Forest model.

\- Calculate risk scores using fuzzy logic.

\- Create local deception resources.

\- Generate security alerts.

\- Recommend responses to suspicious activity.

\- Display security information through a Streamlit dashboard.



\### Technologies Used



\- Python

\- Pandas

\- NumPy

\- Scikit-learn

\- Random Forest

\- Scikit-Fuzzy

\- Streamlit

\- Plotly

\- JSON

\- CSV



\### Project Structure



DICTO/

|

|-- backend/

|   |-- device\_profile.py

|   |-- event\_collector.py

|   |-- detector.py

|   |-- ml\_detector.py

|   |-- risk\_engine.py

|   |-- alert\_manager.py

|   |-- response\_manager.py

|   |-- main.py

|

|-- frontend/

|   |-- dashboard.py

|

|-- deception/

|   |-- decoy\_resource.py

|   |-- decoy\_resource.json

|

|-- data/

|   |-- create\_dataset.py

|   |-- training\_data.csv

|   |-- evaluation\_report.json

|

|-- models/

|   |-- train\_model.py

|   |-- evaluation.py

|   |-- dicto\_random\_forest.joblib

|

|-- logs/

|   |-- events.json

|   |-- alerts.json

|   |-- response\_actions.json

|

|-- tests/

|   |-- test\_dicto.py

|   |-- test\_integration.py

|

|-- requirements.txt

|-- README.md



\### Installation



1\. Install Python.

2\. Open Command Prompt.

3\. Navigate to the DICTO project folder.

4\. Create a virtual environment.



```cmd

python -m venv venv

```



5\. Activate the environment.



```cmd

venv\\Scripts\\activate

```



6\. Install dependencies.



```cmd

python -m pip install -r requirements.txt

```



\### Train the Machine Learning Model



```cmd

python data\\create\_dataset.py

python models\\train\_model.py

```



\### Run the DICTO System



Run event collection:



```cmd

python backend\\event\_collector.py

```



Create the deception resource:



```cmd

python deception\\decoy\_resource.py

```



Run event detection:



```cmd

python backend\\main.py

```



Generate alerts:



```cmd

python backend\\alert\_manager.py

```



Generate response recommendations:



```cmd

python backend\\response\_manager.py

```



\### Start the Dashboard



```cmd

python -m streamlit run frontend\\dashboard.py --server.address 127.0.0.1

```



Open:



http://127.0.0.1:8501



\### Testing



Run automated tests:



```cmd

python -m unittest discover -s tests -p "test\_\*.py" -v

```



The project has passed 11 automated tests in the current development environment.



\### Evaluation Metrics



DICTO evaluates the model using:



\- Accuracy

\- Precision

\- Recall

\- F1-score

\- False Positive Rate

\- Detection Latency



\### Simulated Response Decisions



| Risk Level | Recommended Action |

|---|---|

| LOW | ALLOW |

| MEDIUM | MONITOR |

| HIGH | ISOLATION\_RECOMMENDED |



\### Project Limitations



\- Training data is synthetically generated.

\- Detection results are preliminary demonstrations.

\- The system does not currently perform live network monitoring.

\- Deception interactions are simulated locally.

\- Isolation is a recommendation only; no actual device or network isolation is performed.

\- Real-world detection performance has not been established.



\### Conclusion



DICTO demonstrates how device profiling, machine learning, fuzzy logic, deception resources and security monitoring can be combined in a single local security demonstration system.



All current security events and response actions are simulated.



\### Academic Project



Academic Year: 2026–2027



