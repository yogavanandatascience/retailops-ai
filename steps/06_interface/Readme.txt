STEP 06 - APPLICATION INTERFACE
Course link: Build a usable prototype; prepare an executive demonstration.

WHAT ARE WE DOING?
Make the assistant usable through a browser. FastAPI serves both the API and the HTML/CSS/JavaScript interface, so the project needs only one local backend process.

WHY?
A notebook is useful for experiments, but business users need an understandable application and evidence of what happened.

HOW?
Read retailops/api.py and web/index.html, web/style.css and web/app.js.
Start the server from the root:
  bash run.sh
Open http://127.0.0.1:8000
API documentation: http://127.0.0.1:8000/docs
Choose a synthetic demo identity and use the example buttons.
The execution panel shows status, latency, sources and trace. The interface labels demo versus Ollama mode. No external network resources are required for the interface.

CHECKPOINT
Alex can track ORD-1024 but not ORD-1026. Switch to Maya and track ORD-1026. Try a policy question.

WHAT WE ACCOMPLISH
A functional single-process local web application. FastAPI replaces the originally proposed Streamlit UI to reduce setup complexity.
Next: test reliability and security systematically.
