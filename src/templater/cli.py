import click

from templater.greet import greet


@click.command()
@click.option(
    "--name", '-n',
    required=False,
    default="lam",
    show_default=True,
    type=str,
    help="Name to use with greet"
)
def main(
    name: str
) -> None:
    print(greet(name))

if __name__ == "__main__":
    main()