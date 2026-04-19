from pathlib import Path


# ==============================
# Helpers
# ==============================

def slide_separator():
    return "\n\n---\n\n"


def format_code_block(code):
    return f"```python\n{code}\n```"


# ==============================
# Transformación de bloques
# ==============================

def transform_block_to_slides(block):
    slides = []

    if block.type == "concept":
        slides.append(f"## 📘 Concepto\n\n{block.content}")

    elif block.type == "code":
        slides.append(f"## 💻 Código\n\n{format_code_block(block.content)}")

    elif block.type == "experiment":
        slides.append(f"## 🧪 Experimento\n\n{block.content}")
        slides.append("## 🧪 Implementación\n\n```python\n# escribe tu experimento aquí\n```")

    elif block.type == "insight":
        slides.append(f"## 🔍 Insight\n\n{block.content}")

    elif block.type == "exercise":
        slides.append(f"## 📝 Ejercicio\n\n{block.content}")

    else:
        slides.append(f"## {block.type}\n\n{block.content}")

    return slides


# ==============================
# Generador principal
# ==============================

def generate_slides(lecture, output_path):
    slides_content = []

    # ==============================
    # Header (plantilla base)
    # ==============================

    objectives_text = ""
    if lecture.objectives:
        objectives_text = "\n".join(f"- {obj}" for obj in lecture.objectives)

    header = f"""---
marp: true
theme: default
paginate: true
---

<!-- _class: lead -->

# {lecture.title}

---

## 🎯 Objetivos

{objectives_text}
"""

    slides_content.append(header)

    # ==============================
    # Procesar bloques
    # ==============================

    for block in lecture.blocks:
        block_slides = transform_block_to_slides(block)

        for slide in block_slides:
            slides_content.append(slide)

    # ==============================
    # Unir slides
    # ==============================

    final_content = slide_separator().join(slides_content)

    # ==============================
    # Guardar archivo
    # ==============================

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(final_content)

    print(f"🎞️ Slides generados: {output_path}")