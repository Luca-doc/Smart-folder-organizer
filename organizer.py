-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA512

import argparse
import logging
import shutil
from pathlib import Path

# Configurazione dei log per un output pulito
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%H:%M:%S",
)

CATEGORIES: dict[str, set[str]] = {
    "Immagini": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
    "Documenti": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"},
    "Archivi": {".zip", ".rar", ".tar", ".gz", ".7z"},
    "Audio_Video": {".mp3", ".wav", ".mp4", ".mkv", ".mov"},
    "Codice": {".py", ".js", ".html", ".css", ".json", ".sql"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Altro"


def get_unique_destination(dest_folder: Path, filename: str) -> Path:
    """Evita sovrascritture aggiungendo un contatore se il file esiste già."""
    destination = dest_folder / filename
    counter = 1
    stem = Path(filename).stem
    suffix = Path(filename).suffix

    while destination.exists():
        destination = dest_folder / f"{stem}_{counter}{suffix}"
        counter += 1
    return destination


def organize_directory(target_dir: Path, dry_run: bool = False) -> None:
    if not target_dir.exists() or not target_dir.is_dir():
        logging.error(f"La cartella '{target_dir}' non esiste o non è valida.")
        return

    files_moved = 0

    for item in target_dir.iterdir():
        # Ignora le cartelle e i file nascosti
        if item.is_dir() or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        dest_folder = target_dir / category
        dest_path = get_unique_destination(dest_folder, item.name)

        if dry_run:
            logging.info(f"[DRY-RUN] Sposterei: {item.name} -> {category}/{dest_path.name}")
        else:
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
            logging.info(f"Spostato: {item.name} -> {category}/{dest_path.name}")
            files_moved += 1

    action = "da spostare trovati" if dry_run else "spostati con successo"
    logging.info(f"Operazione completata. File {action}: {files_moved}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organizza automaticamente i file di una cartella per categoria."
    )
    parser.add_argument(
        "path",
        type=Path,
        help="Percorso della cartella da organizzare",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simula lo spostamento senza modificare realmente i file",
    )

    args = parser.parse_args()
    organize_directory(args.path, args.dry_run)


if __name__ == "__main__":
    main()

-----BEGIN PGP SIGNATURE-----

wrsEARYKAG0FgmsQf5wJEGk+RdxQv29tRRQAAAAAABwAIHNhbHRAbm90YXRp
b25zLm9wZW5wZ3Bqcy5vcme5kFBf1hAGLzXUQPrP1ax/LKCPdE3O1PkEWDJ2
wbAraBYhBKvM1XApJFO5swRoPGk+RdxQv29tAABUVgD/R+gXiMo4mnQjt1pr
M5eUzMiUc85k2itX2xdZGkYgLEABAIDxtyvJcYqjvH2G5MqWv+ElvlzJn6ny
kkwYLHcGl2QE
=td/u
-----END PGP SIGNATURE-----
