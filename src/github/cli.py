import typer

from .github import github

app = typer.Typer()
app.command()(github)


def main():
    return app()