from pathlib import Path


def read_input(script_file: str, test: bool = False) -> str:
    """Call as read_input(__file__)."""
    name = "test_input.txt" if test else "input.txt"
    return (Path(script_file).parent / name).read_text()
