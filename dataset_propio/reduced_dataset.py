
from pathlib import Path
import shutil

# Directorio base
BASE_DIR = Path(
    r"C:\Users\User\Desktop\10_Semestre\Procesamiento de imagenes\Proyecto\data\360_v2"
)

# Carpetas originales
SOURCE_DIR = BASE_DIR / "stump"

# Nueva carpeta
DEST_DIR = BASE_DIR / "stump_mitad"

# Subcarpetas que se procesarán
SUBFOLDERS = [
    "images",
    "images_2",
    "images_4",
    "images_8"
]

# Extensiones de imágenes permitidas
IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".tif", ".tiff"
}

for folder_name in SUBFOLDERS:

    source_folder = SOURCE_DIR / folder_name
    dest_folder = DEST_DIR / folder_name

    # Verificar que exista la carpeta original
    if not source_folder.exists():
        print(f"[AVISO] No existe: {source_folder}")
        continue

    # Crear carpeta de destino
    dest_folder.mkdir(parents=True, exist_ok=True)

    # Obtener imágenes y ordenarlas
    images = sorted(
        [
            f for f in source_folder.iterdir()
            if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
        ],
        key=lambda x: x.name
    )

    # Seleccionar una de cada cuatro imágenes
    selected_images = images[::2]

    # Copiar imágenes seleccionadas
    for image_path in selected_images:
        shutil.copy2(
            image_path,
            dest_folder / image_path.name
        )

    print(f"\nCarpeta: {folder_name}")
    print(f"  Imágenes originales: {len(images)}")
    print(f"  Imágenes copiadas:   {len(selected_images)}")

print("\nProceso terminado.")
print(f"Resultado en: {DEST_DIR}")
