# Project Setup and Usage

## 1. Create and Activate Virtual Environment

```
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

## 2. Install Dependencies

Dependencies for this project are managed using the `pyproject.toml` file. Instead of using `requirements.txt`, all required packages are listed in `pyproject.toml` for modern and reproducible Python project management.

To install all dependencies, use the following command:

```
uv sync
```

This will read the `pyproject.toml` and `uv.lock` files and install the necessary packages into your active virtual environment using the `uv` tool.

## 3. Run the Server

```
uv run insights_server.py
```

## 4. Run the LangGraph Agent (with Debugger)

```
langgraph dev --debug-port 5678
```

This will help using the debugger in VS Code.
