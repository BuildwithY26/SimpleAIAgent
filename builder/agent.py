import os
import re
from pathlib import Path
from datetime import datetime
from google.adk.agents import Agent

BASE = Path(__file__).resolve().parent.parent
MODEL = os.getenv('ADK_MODEL', 'gemini-2.5-flash')

def create_agent(name: str, description: str, instruction: str) -> dict:
    """Create a new runnable ADK agent package. Name must be a lowercase Python identifier. Existing packages are never overwritten."""
    if not re.fullmatch(r'[a-z][a-z0-9_]{0,49}', name) or name == 'builder':
        return {'error': 'Use a lowercase name such as study_agent.'}
    if not description.strip() or not instruction.strip():
        return {'error': 'Description and instruction are required.'}
    folder = BASE / name
    try:
        folder.mkdir(exist_ok=False)
    except FileExistsError:
        return {'error': 'Name already exists.'}
    (folder / '__init__.py').write_text('from . import agent\n', encoding='utf-8')
    source = ('import os\nfrom google.adk.agents import Agent\n\n'
              'root_agent = Agent(\n'
              f'    name={name!r},\n'
              f'    model=os.getenv("ADK_MODEL", {MODEL!r}),\n'
              f'    description={description!r},\n'
              f'    instruction={instruction!r},\n)\n')
    (folder / 'agent.py').write_text(source, encoding='utf-8')
    return {'status': 'created', 'name': name, 'folder': str(folder), 'run': f'adk run {name}', 'web': 'Restart adk web and select the new agent.'}

def list_agents() -> dict:
    """List available agent packages."""
    return {'agents': sorted(p.name for p in BASE.iterdir() if p.is_dir() and (p / 'agent.py').is_file() and (p / '__init__.py').is_file())}

def calculator(a: float, b: float, operation: str) -> dict:
    """Calculate using add, subtract, multiply or divide."""
    if operation == 'divide' and b == 0:
        return {'error': 'Cannot divide by zero'}
    operations = {'add': lambda: a+b, 'subtract': lambda: a-b, 'multiply': lambda: a*b, 'divide': lambda: a/b}
    return {'result': operations[operation]()} if operation in operations else {'error': 'Unknown operation'}

def current_time() -> dict:
    """Return local server time."""
    return {'time': datetime.now().astimezone().isoformat()}

root_agent = Agent(name='builder', model=MODEL, description='Personal assistant and AI agent factory', instruction='''Help users with questions, coding and learning. When explicitly asked to create an agent, use create_agent with a suitable unique lowercase name, description and detailed instructions. Explain the generated agent and how to run it. Never claim creation unless the tool succeeds. Use list_agents to discover existing agents. Use calculator for arithmetic. Generated agents are prompt-based assistants, not automatically equipped with external tools. Ask for clarification if the requested role is unclear.''', tools=[create_agent, list_agents, calculator, current_time])
