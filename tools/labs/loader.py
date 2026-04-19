from pathlib import Path
import yaml

from .models import Lab, LabDataset, LabEvaluation


def load_lab(lab_yaml_path: str) -> Lab:
    path = Path(lab_yaml_path)

    if not path.exists():
        raise FileNotFoundError(f"Lab YAML no encontrado: {lab_yaml_path}")

    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}

    datasets = [
        LabDataset(
            name=item["name"],
            type=item["type"],
            path=item["path"]
        )
        for item in data.get("datasets", [])
    ]

    evaluation_data = data.get("evaluation", {}) or {}
    evaluation = LabEvaluation(
        type=evaluation_data.get("type", ""),
        metrics=evaluation_data.get("metrics", []) or []
    )

    lab = Lab(
        id=data.get("id", ""),
        title=data.get("title", ""),
        week=data.get("week", ""),
        notebook=data.get("notebook", ""),
        datasets=datasets,
        objectives=data.get("objectives", []) or [],
        tasks=data.get("tasks", []) or [],
        evaluation=evaluation
    )

    return lab