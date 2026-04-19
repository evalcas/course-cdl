from parser.parser import parse_lecture


def validate_lecture_file(path: str):
    text = open(path, encoding="utf-8").read()

    lecture = parse_lecture(text)

    # Validación adicional
    if len(lecture.blocks) < 3:
        raise ValueError("Lecture demasiado corta")

    print(f"✅ Lecture válida: {lecture.id}")