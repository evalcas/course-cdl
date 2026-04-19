def dispatch(args):
    from .commands import (
        build_lecture,
        build_lab_cmd,
        build_week,
        build_all,
        run_validation,
    )

    if args.lecture:
        build_lecture(args.lecture)

    elif args.lab:
        build_lab_cmd(args.lab)

    elif args.week:
        build_week(args.week)

    elif args.all:
        build_all()

    elif args.validate:
        run_validation()
    else:
        print("⚠️ Comando no válido")