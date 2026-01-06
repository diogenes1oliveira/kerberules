import click


@click.command()
def cli() -> None:
    "Kerberules CLI"
    click.echo("Hello World!")
