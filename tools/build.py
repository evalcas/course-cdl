import argparse

from cli.dispatcher import dispatch


def main():
    parser = argparse.ArgumentParser(
        description="CDL Build System"
    )

    parser.add_argument("--lecture", type=str)
    parser.add_argument("--lab", type=str)
    parser.add_argument("--week", type=str)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--validate", action="store_true")

    args = parser.parse_args()

    dispatch(args)


if __name__ == "__main__":
    main()

## para crear un alias para hacer mas facil la creacion de componentes
## desde la terminal ejecutar
## alias build="python tools/build.py"