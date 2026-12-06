# ADK Agent Builder Kit
Python 3.10+ and a Gemini API key are required.

## Windows setup
Extract the ZIP, open the folder, and double-click start.bat. On the first run, replace YOUR_API_KEY in .env with your key from https://aistudio.google.com/apikey. Save and rerun start.bat.

## Manual setup (PowerShell)
```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
.venv\Scripts\adk.exe web
```
Open http://localhost:8000 and select builder.

## Example prompts
- Create a Python tutor agent named python_tutor.
- Create a SQL interview preparation agent.
- List all agents.
- Multiply 25 by 40.

New packages appear in the project root. Restart the ADK web server to select them, or run `.venv\Scripts\adk.exe run python_tutor`.
Generated agents have custom instructions but no external tools by default. They are not independently trained models. Model availability and API quotas depend on your Google account. Never share your .env file.
