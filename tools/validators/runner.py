from pathlib import Path

from .notebook_validator import validate_notebook
from .dataset_validator import validate_local_dataset, validate_url_dataset
from .lecture_validator import validate_lecture_file


def validate_lecture_build(lecture_id: str):
    notebook_path = Path(f"build/notebooks/{lecture_id}.ipynb")

    if notebook_path.exists():
        validate_notebook(notebook_path)


def validate_lab_datasets(lab_dir: Path):
    datasets_path = lab_dir / "datasets"

    if not datasets_path.exists():
        return

    for file in datasets_path.iterdir():
        if file.is_file():
            validate_local_dataset(file)


def validate_all():
    print("\n🔍 Ejecutando validaciones completas...")

    # Validar notebooks
    notebooks = Path("build/notebooks")
    if notebooks.exists():
        for nb in notebooks.glob("*.ipynb"):
            validate_notebook(nb)

    # Validar datasets
    labs = Path("build/labs")
    if labs.exists():
        for lab in labs.rglob("*"):
            if lab.is_dir():
                validate_lab_datasets(lab)

    print("\n✅ Validación completa finalizada")