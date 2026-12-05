#!/usr/bin/env python3
import logging
import sys
from generator import generate_all_files
from loader import DataLoader

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

def main():
    logging.info("=== Начало обработки данных ===")
    logging.info("Генерация файлов...")
    try:
        generate_all_files()
        logging.info("Генерация завершена")
    except Exception as e:
        logging.error(f"Ошибка генерации файлов: {e}")
        return 1
    logging.info("Загрузка данных в БД...")
    loader = DataLoader()
    try:
        loaded = loader.load_all_files()
        logging.info(f"Загрузка завершена. Загружено файлов: {loaded}")
    except Exception as e:
        logging.error(f"Ошибка загрузки данных: {e}")
        return 1
    finally:
        loader.close()
    logging.info("=== Обработка завершена ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())
