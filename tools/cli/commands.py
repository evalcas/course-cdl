from pathlib import Path

from parser.parser import parse_lecture
from generators.notebook import generate_notebook
from generators.slides import generate_slides
from labs.builder import build_lab
from validators.runner import validate_all


# ==============================
# BUILD LECTURE
# ==============================

def build_lecture(lecture_path: str):
    path = Path(lecture_path)

    if not path.exists():
        print(f"❌ Lecture no encontrada: {lecture_path}")
        return

    print(f"\n📘 Lecture: {path.name}")

    try:
        text = path.read_text(encoding="utf-8")
        lecture = parse_lecture(text)

        generate_notebook(lecture, f"build/notebooks/{lecture.id}.ipynb")
        generate_slides(lecture, f"build/slides/{lecture.id}.md")

        print("✅ Lecture generada")

    except Exception as e:
        print(f"🚨 ERROR: {e}")


# ==============================
# BUILD LAB
# ==============================

def build_lab_cmd(lab_path: str):
    try:
        build_lab(lab_path)
    except Exception as e:
        print(f"🚨 ERROR LAB: {e}")


# ==============================
# BUILD WEEK
# ==============================

def build_week(week: str):
    base = Path(f"content/weeks/{week}")

    if not base.exists():
        print(f"❌ Semana no encontrada: {week}")
        return

    print(f"\n📦 Construyendo semana: {week}")

    # Lectures
    lectures_path = base / "lectures"
    if lectures_path.exists():
        for lecture_file in lectures_path.rglob("lecture.md"):
            build_lecture(str(lecture_file))

    # Labs
    labs_path = base / "labs"
    if labs_path.exists():
        for lab_file in labs_path.rglob("lab.yaml"):
            build_lab_cmd(str(lab_file))

    print(f"✅ Semana {week} construida")


# ==============================
# BUILD ALL
# ==============================

def build_all():
    base = Path("content/weeks")

    if not base.exists():
        print("❌ No existe carpeta content/weeks")
        return

    print("\n🚀 Construyendo TODO el curso")

    for week_dir in base.iterdir():
        if week_dir.is_dir():
            build_week(week_dir.name)

    print("\n✅ Curso completo generado")

def run_validation():
    try:
        validate_all()
    except Exception as e:
        print(f"🚨 ERROR VALIDACIÓN: {e}")