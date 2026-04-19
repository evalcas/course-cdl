from pathlib import Path
import shutil
import urllib.request

from .loader import load_lab
from .validator import validate_lab


def download_file(url: str, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, output_path)


def build_lab(lab_yaml_path: str):
    lab_yaml = Path(lab_yaml_path)
    base_dir = lab_yaml.parent

    lab = load_lab(lab_yaml_path)
    validate_lab(lab, base_dir)

    output_dir = Path("build/labs") / lab.week / lab.id
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copiar notebook
    notebook_src = base_dir / lab.notebook
    notebook_dst = output_dir / "notebook.ipynb"
    shutil.copy2(notebook_src, notebook_dst)

    # Preparar datasets
    datasets_dir = output_dir / "datasets"
    datasets_dir.mkdir(parents=True, exist_ok=True)

    for ds in lab.datasets:
        if ds.type == "local":
            src = base_dir / ds.path
            dst = datasets_dir / Path(ds.path).name
            shutil.copy2(src, dst)

        elif ds.type == "url":
            dst = datasets_dir / Path(ds.path).name
            download_file(ds.path, dst)

    # Archivo descriptivo mínimo
    readme_path = output_dir / "README.md"
    readme_content = f"# {lab.title}\n\n"
    readme_content += f"**ID:** {lab.id}\n\n"
    readme_content += "## Objetivos\n"
    for obj in lab.objectives:
        readme_content += f"- {obj}\n"

    readme_content += "\n## Tareas\n"
    for task in lab.tasks:
        readme_content += f"- {task}\n"

    if lab.evaluation.metrics:
        readme_content += "\n## Evaluación\n"
        for metric in lab.evaluation.metrics:
            readme_content += f"- {metric}\n"

    readme_path.write_text(readme_content, encoding="utf-8")

    print(f"🧪 Lab generado correctamente: {output_dir}")