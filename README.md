# C++ Programming Error Advisor

A C++ troubleshooting expert system using Gemini for structured symptom extraction, Python/Pydantic for validation and confirmation, and a Python rule-based inference engine (`inference_engine.py` + `knowledge_base.py`) for diagnostic reasoning.

## Requirements

- Python 3.11 or newer
- A Gemini API key

## First-time setup

1. Install Python.
2. Copy `api_config_template.env` to `api_config.env`.
3. Open `api_config.env` and replace the placeholder with your Gemini API key:

   ```env
   GEMINI_API_KEY=your_actual_api_key
   ```

   Keep `api_config.env` private. Do not upload it or commit it to Git.

## Run on Windows

Double-click `start_windows.bat`.

The script creates `.venv`, installs the Python dependencies from `python_dependencies.txt`, and starts Streamlit.

## Open on another device

When Streamlit is running, it prints a local URL and a network URL.

- Open the local URL on the computer running C++ Programming Error Advisor.
- To test from a phone on the same Wi-Fi network, open the displayed network URL.
- The computer running C++ Programming Error Advisor must remain powered on and connected.
- For access from outside your local network, the application needs to be deployed to a publicly reachable hosting service. That hosted deployment is a separate step and is not included in these local launcher scripts.

## Project files

- `user_interface.py` — Streamlit user interface
- `diagnostic_manager.py` — manages the diagnostic workflow
- `symptom_extractor.py` — Gemini structured extraction, Pydantic models and validation
- `inference_engine.py` — Python rule-based inference engine
- `knowledge_base.py` — Python knowledge base (300+ assertions and 100 diagnostic rules)

## Notes

- The knowledge base (`knowledge_base.py`) and inference engine (`inference_engine.py`) are kept as separate modular Python files.
