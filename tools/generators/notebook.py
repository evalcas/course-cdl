import nbformat as nbf
from pathlib import Path


# ==============================
# Helpers de creación de celdas
# ==============================

def create_markdown_cell(text: str):
    return nbf.v4.new_markdown_cell(text)


def create_code_cell(code: str):
    return nbf.v4.new_code_cell(code)


def create_separator():
    return create_markdown_cell("---")


# ==============================
# Transformación de bloques DSL
# ==============================

def transform_block(block):
    """
    Convierte un bloque DSL en una lista de celdas.
    """
    cells = []

    if block.type == "concept":
        cells.append(create_markdown_cell(f"## 📘 Concepto\n\n{block.content}"))

    elif block.type == "code":
        cells.append(create_markdown_cell("## 💻 Código"))
        cells.append(create_code_cell(block.content))

    elif block.type == "experiment":
        cells.append(create_markdown_cell(f"## 🧪 Experimento\n\n{block.content}"))
        cells.append(create_code_cell("# Escribe aquí tu experimento\n"))

    elif block.type == "insight":
        cells.append(create_markdown_cell(f"## 🔍 Insight\n\n{block.content}"))

    elif block.type == "exercise":
        cells.append(create_markdown_cell(f"## 📝 Ejercicio\n\n{block.content}"))
        cells.append(create_code_cell("# TODO: implementar solución\n"))

    else:
        # fallback genérico
        cells.append(create_markdown_cell(f"## {block.type}\n\n{block.content}"))

    # Separador visual entre bloques
    cells.append(create_separator())

    return cells


# ==============================
# Generador principal
# ==============================

def generate_notebook(lecture, output_path):
    """
    Genera un notebook Jupyter a partir de una lecture parseada.
    """
    nb = nbf.v4.new_notebook()

    cells = []

    # ==============================
    # Header del notebook
    # ==============================

    cells.append(create_markdown_cell(f"# {lecture.title}"))

    if lecture.objectives:
        objectives_text = "\n".join(f"- {obj}" for obj in lecture.objectives)
        cells.append(create_markdown_cell(f"## 🎯 Objetivos\n\n{objectives_text}"))

    cells.append(create_separator())

    # ==============================
    # Procesamiento de bloques
    # ==============================

    for block in lecture.blocks:
        block_cells = transform_block(block)
        cells.extend(block_cells)

    # ==============================
    # Metadata del notebook
    # ==============================

    nb["cells"] = cells

    nb["metadata"] = {
        "course": "Sistemas Inteligentes",
        "generated_by": "CDL System",
        "lecture_id": lecture.id,
        "week": lecture.week
    }

    # ==============================
    # Guardado seguro
    # ==============================

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)

    print(f"📓 Notebook generado correctamente: {output_path}")