from nbclient import NotebookClient
import nbformat
from pathlib import Path
import yaml

config = yaml.safe_load(open("config/course.yaml"))

kernel_name = config.get("kernel", "python3")


def validate_notebook(notebook_path: str):
    path = Path(notebook_path)

    if not path.exists():
        raise FileNotFoundError(f"Notebook no encontrado: {notebook_path}")

    nb = nbformat.read(path, as_version=4)

    client = NotebookClient(nb, timeout=120, kernel_name=kernel_name)

    try:
        client.execute()
        print(f"✅ Notebook válido: {path.name}")
    except Exception as e:
        raise RuntimeError(f"❌ Error ejecutando notebook {path.name}: {e}")