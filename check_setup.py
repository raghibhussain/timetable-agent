
from pathlib import Path
import importlib.util

print("Checking Smart Schedule Maker setup...\n")

required_dirs = [
    "data/sample",
    "data/instances",
    "models_saved",
    "results",
    "src/nn",
    "src/api",
    "notebooks",
    "tests",
]

for directory in required_dirs:
    status = Path(directory).is_dir()
    print(f"{'OK' if status else 'MISSING'}: {directory}")

required_packages = [
    "torch",
    "ortools",
    "pandas",
    "numpy",
    "sklearn",
    "streamlit",
]

print("\nChecking Python packages...")

for package in required_packages:
    installed = importlib.util.find_spec(package) is not None
    print(f"{'OK' if installed else 'MISSING'}: {package}")

print("\nSetup verification completed.")
