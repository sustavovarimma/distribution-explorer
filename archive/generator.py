import csv
import os
import random
import string
import logging
from archive.config import SHOPS_COUNT, CASH_REGISTERS_PER_SHOP, RECORDS_PER_FILE, PRODUCTS, DATA_DIR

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
