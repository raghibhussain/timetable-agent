
from pathlib import Path

ROOT = Path(".")

DIRS = [
    "data/sample",
    "data/instances",
    "models_saved",
    "results",
    "src/nn",
    "src/api",
    "notebooks",
    "tests",
]

FILES = [
    "src/__init__.py",
    "src/nn/__init__.py",
    "src/api/__init__.py",
    "src/models.py",
    "src/solver.py",
    "src/validator.py",
    "src/generator.py",
    "src/explain.py",
    "src/agent.py",
    "src/io_utils.py",
    "src/llm_parser.py",
    "src/experiment.py",
    "src/nn/scorer.py",
    "src/nn/warmstart.py",
    "src/nn/gnn.py",
    "src/api/main.py",
    "app.py",
    "check_setup.py",
    "tests/test_core.py",
    "README.md",
    ".gitignore",
    ".env.example",
    "requirements.txt",
]

for directory in DIRS:
    (ROOT / directory).mkdir(parents=True, exist_ok=True)

for filename in FILES:
    path = ROOT / filename
    if not path.exists():
        path.touch()

print("Project skeleton created successfully!")
