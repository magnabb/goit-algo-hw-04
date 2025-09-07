import sys
from pathlib import Path


def ensure_dir(dir):
    Path(dir).mkdir(parents=True, exist_ok=True)


def copy_file(file, to):
    destination = to.joinpath(file.suffix.strip("."))

    ensure_dir(destination)

    destination = destination.joinpath(file.name)

    destination.touch()
    destination.write_bytes(file.read_bytes())

    print(f"{str(file)} -> {destination}")


def copy_tree(path: Path, dest_dir) -> None:
    if path.is_dir() and not _is_hidden(path):
        for child in path.iterdir():
            copy_tree(child, dest_dir)

    if path.is_file() and not path.is_symlink() and not _is_hidden(path):
        copy_file(path, dest_dir)


def _is_hidden(path: Path) -> bool:
    return path.name[0] == '.'


def main():
    if len(sys.argv) < 2:
        print("Помилка: потрібно вказати шлях до вихідної директорії", file=sys.stderr)
        print("Використання: python dirs.py <вихідна_директорія> [директорія_призначення]", file=sys.stderr)
        return 1

    source_dir = Path(sys.argv[1])

    if not source_dir.exists():
        print(f"Помилка: директорія '{source_dir}' не існує", file=sys.stderr)
        return 1

    if not source_dir.is_dir():
        print(f"Помилка: '{source_dir}' не є директорією", file=sys.stderr)
        return 1

    if len(sys.argv) >= 3:
        dest_dir = Path(sys.argv[2])
    else:
        dest_dir = Path("dist")

    print(f"Вихідна директорія: {source_dir.absolute()}")
    print(f"Директорія призначення: {dest_dir.absolute()}")
    print("=" * 50)

    copy_tree(source_dir, dest_dir)

    return 0


if __name__ == "__main__":
    sys.exit(main())
