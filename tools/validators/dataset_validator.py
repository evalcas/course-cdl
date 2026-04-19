from pathlib import Path
import urllib.request


def validate_local_dataset(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Dataset local no existe: {path}")


def validate_url_dataset(url: str):
    try:
        response = urllib.request.urlopen(url)
        if response.status != 200:
            raise ValueError(f"Dataset remoto inválido: {url}")
    except Exception:
        raise ValueError(f"No se puede acceder al dataset remoto: {url}")