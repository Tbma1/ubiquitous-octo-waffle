#!/usr/bin/env python3
import os
import time
from datetime import datetime
try:
    from picamzero import Camera
except ImportError:
    print("Ошибка: Библиотека 'picamzero' не установлена.")
    print("Установите её командой: pip install picamzero")
    exit()

def take_photo_here():
    # --- Шаг 1: Определяем путь к текущему скрипту ---
    # `os.path.abspath(__file__)` получает абсолютный путь к этому .py файлу.
    # `os.path.dirname(...)` отрезает имя файла, оставляя только путь к папке.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Родная директория: {script_dir}")

    # --- Шаг 2: Генерируем уникальное имя для фото ---
    # Получаем текущее время в формате ГГГГММДД_ЧЧММСС
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"image_{timestamp}.jpg"

    # --- Шаг 3: Составляем полный путь для сохранения ---
    full_save_path = os.path.join(script_dir, filename)
    print(f"Фото будет сохранено как: {full_save_path}")

    # --- Шаг 4: Инициализируем камеру и делаем снимок ---
    try:
        print("Инициализация камеры...")
        cam = Camera()
        
        # Даем камере немного времени на настройку экспозиции (2 секунды)
        print("Камера готова. Делаю снимок через 2 секунды...")
        time.sleep(2)
        
        # Делаем снимок и сохраняем по полному пути
        cam.take_photo(full_save_path)
        print("✅ Успех! Снимок сохранен.")
        
    except Exception as e:
        print(f"❌ Произошла ошибка при работе с камерой: {e}")

if __name__ == "__main__":
    take_photo_here()
