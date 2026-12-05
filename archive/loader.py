import os
import csv
import re
from datetime import datetime
import logging
from archive.config import DATA_DIR
from archive.db_manager import DatabaseManager

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataLoader:
    def __init__(self):
        self.db = DatabaseManager()
        self.processed_files = set()

    def parse_filename(self, filename):
        pattern = r'^(\d+)_(\d+)\.csv$'
        match = re.match(pattern, filename)
        if match:
            return int(match.group(1)), int(match.group(2))
        return None, None

    def load_file(self, filepath):
        filename = os.path.basename(filepath)
        shop_num, cash_num = self.parse_filename(filename)
        if shop_num is None or cash_num is None:
            logging.warning(f"Пропущен файл с неправильным именем: {filename}")
            return False
        today = datetime.now().date()
        if self.db.check_duplicate(shop_num, cash_num, today):
            logging.info(f"Данные за {today} уже загружены для магазина {shop_num}, кассы {cash_num}")
            return False
        records = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    row['amount'] = int(row['amount'])
                    row['price'] = float(row['price'])
                    row['discount'] = float(row['discount']) if row['discount'] else 0
                    records.append(row)
        except Exception as e:
            logging.error(f"Ошибка чтения файла {filename}: {e}")
            return False
        if records:
            try:
                self.db.insert_records(records, shop_num, cash_num, today)
                self.processed_files.add(filename)
                logging.info(f"Успешно загружен файл: {filename}")
                return True
            except Exception as e:
                logging.error(f"Ошибка загрузки файла {filename}: {e}")
                return False
        return False

    def load_all_files(self):
        if not os.path.exists(DATA_DIR):
            logging.warning(f"Папка {DATA_DIR} не существует")
            return
        files = os.listdir(DATA_DIR)
        csv_files = [f for f in files if f.endswith('.csv')]
        logging.info(f"Найдено CSV-файлов: {len(csv_files)}")
        loaded_count = 0
        for filename in csv_files:
            filepath = os.path.join(DATA_DIR, filename)
            if self.load_file(filepath):
                loaded_count += 1
        logging.info(f"Загружено файлов: {loaded_count} из {len(csv_files)}")
        return loaded_count

    def close(self):
        self.db.close()

if __name__ == "__main__":
    loader = DataLoader()
    try:
        loader.load_all_files()
    finally:
        loader.close()
