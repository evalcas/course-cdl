import re
from typing import List

from .models import Block, Lecture
from .utils import parse_frontmatter


BLOCK_PATTERN = re.compile(
    r":::(\w+)(.*?):::",
    re.DOTALL
)


REQUIRED_BLOCKS = {"concept", "code", "exercise"}


def parse_blocks(content: str) -> List[Block]:
    """
    Extrae bloques DSL del contenido.
    """
    matches = BLOCK_PATTERN.findall(content)

    if not matches:
        raise ValueError("❌ No se encontraron bloques DSL en la lecture")

    blocks = []

    for block_type, block_content in matches:
        block_type = block_type.strip()
        block_content = block_content.strip()

        if not block_type:
            raise ValueError("❌ Bloque sin tipo")

        if not block_content:
            raise ValueError(f"❌ Bloque vacío detectado: {block_type}")

        blocks.append(
            Block(
                type=block_type,
                content=block_content
            )
        )

    return blocks


def validate_metadata(metadata: dict):
    """
    Valida metadata obligatoria.
    """
    required_fields = ["id", "title", "week"]

    for field in required_fields:
        if field not in metadata or not metadata[field]:
            raise ValueError(f"❌ Metadata faltante o vacía: {field}")


def validate_blocks(blocks: List[Block]):
    """
    Valida estructura de bloques.
    """
    found_types = {b.type for b in blocks}

    # Validar bloques mínimos
    missing = REQUIRED_BLOCKS - found_types

    if missing:
        raise ValueError(
            f"❌ Faltan bloques obligatorios: {missing}"
        )


def parse_lecture(text: str) -> Lecture:
    """
    Parsea una lecture completa.
    """
    metadata, content = parse_frontmatter(text)

    # Validación metadata
    validate_metadata(metadata)

    # Parse bloques
    blocks = parse_blocks(content)

    # Validación bloques
    validate_blocks(blocks)

    return Lecture(
        id=metadata.get("id"),
        title=metadata.get("title"),
        week=metadata.get("week"),
        objectives=metadata.get("objectives", []),
        blocks=blocks
    )