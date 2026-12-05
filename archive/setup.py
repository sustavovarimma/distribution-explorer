import os


def create_all_files():
    """Создает все файлы проекта с нужным содержимым"""

    files_content = {
        'config.py': '''import os
from datetime import datetime

# Настройки генерации
SHOPS_COUNT = 5
CASH_REGISTERS_PER_SHOP = 3
RECORDS_PER_FILE = 100

# Категории товаров
CATEGORIES = [
    'Бытовая химия',
    'Текстиль',
    'Посуда',
    'Кухонная утварь',
    'Декор',
    'Освещение',
    'Мебель',
    'Ковры'
]

# Товары с ценами и категориями
PRODUCTS = [
    {'name': 'Порошок стиральный 3кг', 'category': 'Бытовая химия', 'price': 450},
    {'name': 'Средство для мытья посуды 500мл', 'category': 'Бытовая химия', 'price': 120},
    {'name': 'Чистящее средство для стекол', 'category': 'Бытовая химия', 'price': 180},
    {'name': 'Средство для унитаза', 'category': 'Бытовая химия', 'price': 150},
    {'name': 'Кондиционер для белья 1л', 'category': 'Бытовая химия', 'price': 320},
    {'name': 'Полотенце банное 70х140', 'category': 'Текстиль', 'price': 550},
    {'name': 'Простыня хб', 'category': 'Текстиль', 'price': 890},
    {'name': 'Наволочка 50х70', 'category': 'Текстиль', 'price': 350},
    {'name': 'Плед 150х200', 'category': 'Текстиль', 'price': 1200},
    {'name': 'Скатерть 140х200', 'category': 'Текстиль', 'price': 750},
    {'name': 'Тарелка глубокая 24см', 'category': 'Посуда', 'price': 280},
    {'name': 'Кружка 350мл', 'category': 'Посуда', 'price': 190},
    {'name': 'Сковорода 26см', 'category': 'Посуда', 'price': 850},
    {'name': 'Кастрюля 4л', 'category': 'Посуда', 'price': 1200},
    {'name': 'Салатница 3л', 'category': 'Посуда', 'price': 450},
    {'name': 'Нож 20см', 'category': 'Кухонная утварь', 'price': 680},
    {'name': 'Доска разделочная 40х30', 'category': 'Кухонная утварь', 'price': 320},
    {'name': 'Набор ложек 6шт', 'category': 'Кухонная утварь', 'price': 420},
    {'name': 'Терка 4-сторонняя', 'category': 'Кухонная утварь', 'price': 280},
    {'name': 'Скалка', 'category': 'Кухонная утварь', 'price': 240}
]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

DB_CONFIG = {
    'dbname': 'trade_data',
    'user': 'postgres',
    'password': 'postgres',
    'host': 'localhost',
    'port': 5432
}

def get_date_str():
    return datetime.now().strftime('%Y-%m-%d')
''',

        'generator.py': '''import csv
import os
import random
import string
import logging
from config import SHOPS_COUNT, CASH_REGISTERS_PER_SHOP, RECORDS_PER_FILE, PRODUCTS, DATA_DIR

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_doc_id():
    return f"{random.randint(10000, 99999)}-{''.join(random.choices(string.ascii_uppercase, k=4))}"

def generate_record():
    product = random.choice(PRODUCTS)
    amount = random.randint(1, 5)
    price = product['price']
    discount = random.choice([0, 10, 20, 30, 50]) if random.random() > 0.3 else 0
    return {
        'doc_id': generate_doc_id(),
        'item': product['name'],
        'category': product['category'],
        'amount': amount,
        'price': price,
        'discount': discount
    }

def generate_file(shop_num, cash_num):
    os.makedirs(DATA_DIR, exist_ok=True)
    filename = f"{shop_num}_{cash_num}.csv"
    filepath = os.path.join(DATA_DIR, filename)
    records = []
    num_checks = random.randint(RECORDS_PER_FILE // 2, RECORDS_PER_FILE)
    for _ in range(num_checks):
        doc_id = generate_doc_id()
        num_items = random.randint(1, 3)
        for _ in range(num_items):
            record = generate_record()
            record['doc_id'] = doc_id
            records.append(record)
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['doc_id', 'item', 'category', 'amount', 'price', 'discount'])
        writer.writeheader()
        writer.writerows(records)
    logging.info(f"Сгенерирован файл: {filename} ({len(records)} записей)")
    return filepath

def generate_all_files():
    generated_files = []
    for shop_num in range(1, SHOPS_COUNT + 1):
        for cash_num in range(1, CASH_REGISTERS_PER_SHOP + 1):
            filepath = generate_file(shop_num, cash_num)
            generated_files.append(filepath)
    logging.info(f"Всего сгенерировано файлов: {len(generated_files)}")
    return generated_files

if __name__ == "__main__":
    generate_all_files()
''',

        'db_manager.py': '''import psycopg2
from psycopg2.extras import execute_batch
from datetime import datetime
import logging
from config import DB_CONFIG

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DatabaseManager:
    def __init__(self):
        self.conn = None
        self.connect()
        self.init_tables()

    def connect(self):
        try:
            self.conn = psycopg2.connect(**DB_CONFIG)
            logging.info("Подключение к БД установлено")
        except Exception as e:
            logging.error(f"Ошибка подключения к БД: {e}")
            raise

    def init_tables(self):
        create_tables_query = """
        CREATE TABLE IF NOT EXISTS receipts (
            id SERIAL PRIMARY KEY,
            doc_id VARCHAR(20) NOT NULL,
            item VARCHAR(255) NOT NULL,
            category VARCHAR(100) NOT NULL,
            amount INTEGER NOT NULL,
            price DECIMAL(10, 2) NOT NULL,
            discount DECIMAL(10, 2) DEFAULT 0,
            shop_num INTEGER NOT NULL,
            cash_num INTEGER NOT NULL,
            receipt_date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE INDEX IF NOT EXISTS idx_receipts_doc_id ON receipts(doc_id);
        CREATE INDEX IF NOT EXISTS idx_receipts_date ON receipts(receipt_date);
        CREATE INDEX IF NOT EXISTS idx_receipts_shop_cash ON receipts(shop_num, cash_num);
        """
        try:
            with self.conn.cursor() as cur:
                cur.execute(create_tables_query)
                self.conn.commit()
                logging.info("Таблицы созданы/проверены")
        except Exception as e:
            logging.error(f"Ошибка создания таблиц: {e}")
            raise

    def insert_records(self, records, shop_num, cash_num, receipt_date):
        if not records:
            return 0
        insert_query = """
        INSERT INTO receipts (doc_id, item, category, amount, price, discount, shop_num, cash_num, receipt_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        data = []
        for record in records:
            data.append((
                record['doc_id'],
                record['item'],
                record['category'],
                record['amount'],
                record['price'],
                record.get('discount', 0),
                shop_num,
                cash_num,
                receipt_date
            ))
        try:
            with self.conn.cursor() as cur:
                execute_batch(cur, insert_query, data, page_size=100)
                self.conn.commit()
                logging.info(f"Вставлено {len(data)} записей для магазина {shop_num}, кассы {cash_num}")
                return len(data)
        except Exception as e:
            logging.error(f"Ошибка вставки данных: {e}")
            self.conn.rollback()
            raise

    def close(self):
        if self.conn:
            self.conn.close()
            logging.info("Соединение с БД закрыто")

    def check_duplicate(self, shop_num, cash_num, receipt_date):
        query = """
        SELECT COUNT(*) FROM receipts 
        WHERE shop_num = %s AND cash_num = %s AND receipt_date = %s
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (shop_num, cash_num, receipt_date))
            count = cur.fetchone()[0]
            return count > 0
''',

        'loader.py': '''import os
import csv
import re
from datetime import datetime
import logging
from config import DATA_DIR
from db_manager import DatabaseManager

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataLoader:
    def __init__(self):
        self.db = DatabaseManager()
        self.processed_files = set()

    def parse_filename(self, filename):
        pattern = r'^(\\d+)_(\\d+)\\.csv$'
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
''',

        'main.py': '''#!/usr/bin/env python3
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
''',

        'requirements.txt': '''psycopg2-binary==2.9.9
python-dotenv==1.0.0
'''
    }

    # Создаем папку data, если её нет
    os.makedirs('../data', exist_ok=True)

    # Записываем файлы
    for filename, content in files_content.items():
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Создан/обновлен файл: {filename}")

    print("\n✅ Все файлы успешно созданы!")
    print("\nТеперь вы можете запустить генератор:")
    print("python generator.py")


if __name__ == "__main__":
    create_all_files()