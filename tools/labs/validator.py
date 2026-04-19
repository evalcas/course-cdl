from pathlib import Path

from .models import Lab


def validate_lab(lab: Lab, base_dir: Path):
    if not lab.id:
        raise ValueError("Lab sin id")

    if not lab.title:
        raise ValueError("Lab sin title")

    if not lab.week:
        raise ValueError("Lab sin week")

    if not lab.notebook:
        raise ValueError("Lab sin notebook")

    notebook_path = base_dir / lab.notebook
    if not notebook_path.exists():
        raise FileNotFoundError(f"Notebook del laboratorio no existe: {notebook_path}")

    for ds in lab.datasets:
        if ds.type not in {"url", "local"}:
            raise ValueError(f"Tipo de dataset inválido: {ds.type}")

        if ds.type == "local":
            ds_path = base_dir / ds.path
            if not ds_path.exists():
                raise FileNotFoundError(f"Dataset local no existe: {ds_path}")