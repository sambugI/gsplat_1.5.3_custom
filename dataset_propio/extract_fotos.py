
import cv2
import os

# Ruta relativa del video
video_path = r"Jaime_videos\Jaime_video.mp4"

# Carpeta donde guardar las imágenes
output_dir = r"Jaime_videos_cuarto\images"
os.makedirs(output_dir, exist_ok=True)

# Abrir video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise ValueError("No se pudo abrir el video.")

# Información del video
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print("FPS:", fps)
print("Total de frames:", total_frames)
print("Duración:", total_frames / fps, "segundos")

# Extraer 2 imágenes por segundo
frames_per_second = 0.75
interval = max(1, round(fps / frames_per_second))

frame_number = 0
saved_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    if frame_number % interval == 0:
        filename = os.path.join(
            output_dir,
            f"frame_{saved_count:05d}.jpg"
        )

        cv2.imwrite(
            filename,
            frame,
            [cv2.IMWRITE_JPEG_QUALITY, 95]
        )

        saved_count += 1

    frame_number += 1

cap.release()

print(f"\nExtracción completada: {saved_count} imágenes.")
print(f"Imágenes guardadas en: {output_dir}")
