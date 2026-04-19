import argparse
from pathlib import Path


def build_lecture(lecture_path):
    path = Path(lecture_path)

    if not path.exists():
        print(f"❌ Lecture no encontrada: {lecture_path}")
        return

    print(f"📘 Procesando lecture: {path.name}")

    content = path.read_text()

    print("------ CONTENIDO ------")
    print(content[:300])
    print("----------------------")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lecture", type=str)

    args = parser.parse_args()

    if args.lecture:
        build_lecture(args.lecture)
    else:
        print("⚠️ Debes especificar --lecture")


if __name__ == "__main__":
    main()