import yaml


def parse_frontmatter(text: str):
    """
    Extrae metadata YAML y contenido restante.
    """
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)

    if len(parts) < 3:
        raise ValueError("Frontmatter mal formado")

    metadata_raw = parts[1]
    content = parts[2]

    metadata = yaml.safe_load(metadata_raw) or {}

    return metadata, content.strip()