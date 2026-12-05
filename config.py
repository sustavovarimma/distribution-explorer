import os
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
    'password': 'postgres123',  # ← Новый простой пароль
    'host': 'localhost',
    'port': 5432
}

def get_date_str():
    return datetime.now().strftime('%Y-%m-%d')

