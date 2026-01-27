import typer

from techsupport.clone_agreements.app import app as clone_agreements_app

app = typer.Typer(
    name="techsupport", help="MPT Platform tech support utility commands."
)
app.add_typer(clone_agreements_app, name="agreements")


def main():  # pragma: no cover
    app()


if __name__ == "__main__":  # pragma: no cover
    main()
