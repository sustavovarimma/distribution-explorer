import psycopg2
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
            logging.info("✅ Подключение к БД установлено")
        except Exception as e:
            logging.error(f"❌ Ошибка подключения к БД: {e}")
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
                logging.info("✅ Таблицы созданы/проверены")
        except Exception as e:
            logging.error(f"❌ Ошибка создания таблиц: {e}")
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
                logging.info(f"✅ Вставлено {len(data)} записей для магазина {shop_num}, кассы {cash_num}")
                return len(data)
        except Exception as e:
            logging.error(f"❌ Ошибка вставки данных: {e}")
            self.conn.rollback()
            raise

    def close(self):
        if self.conn:
            self.conn.close()
            logging.info("✅ Соединение с БД закрыто")

    def check_duplicate(self, shop_num, cash_num, receipt_date):
        query = """
        SELECT COUNT(*) FROM receipts 
        WHERE shop_num = %s AND cash_num = %s AND receipt_date = %s
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (shop_num, cash_num, receipt_date))
            count = cur.fetchone()[0]
            return count > 0

if __name__ == "__main__":
    try:
        db = DatabaseManager()
        print("✅ Скрипт db_manager.py выполнен успешно!")
        db.close()
    except Exception as e:
        print(f"❌ Ошибка: {e}")