import psycopg2
import csv
from archive.config import DB_CONFIG


def export_to_csv():
    try:
        print("🔄 Подключение к БД...")
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        print("✅ Подключено!")

        # 1. Экспорт всех данных
        print("📤 Экспорт всех данных...")
        cur.execute("SELECT * FROM receipts ORDER BY receipt_date")
        rows = cur.fetchall()
        colnames = [desc[0] for desc in cur.description]

        with open('receipts_full.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(colnames)
            writer.writerows(rows)
        print(f"✅ Экспортировано {len(rows)} записей в receipts_full.csv")

        # 2. Статистика по магазинам
        print("📊 Экспорт статистики по магазинам...")
        cur.execute("""
            SELECT 
                shop_num,
                COUNT(*) as items,
                SUM(amount) as units,
                SUM(amount * price) as revenue,
                ROUND(AVG(price), 2) as avg_price
            FROM receipts
            GROUP BY shop_num
            ORDER BY revenue DESC
        """)
        rows = cur.fetchall()
        with open('shop_stats.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['shop_num', 'items', 'units', 'revenue', 'avg_price'])
            writer.writerows(rows)
        print("✅ shop_stats.csv создан")

        # 3. Продажи по категориям
        print("📊 Экспорт статистики по категориям...")
        cur.execute("""
            SELECT 
                category,
                SUM(amount) as units,
                SUM(amount * price) as revenue,
                ROUND(AVG(price), 2) as avg_price
            FROM receipts
            GROUP BY category
            ORDER BY revenue DESC
        """)
        rows = cur.fetchall()
        with open('category_stats.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['category', 'units', 'revenue', 'avg_price'])
            writer.writerows(rows)
        print("✅ category_stats.csv создан")

        # 4. Топ-10 товаров
        print("📊 Экспорт топ-10 товаров...")
        cur.execute("""
            SELECT 
                item,
                category,
                SUM(amount) as sold,
                SUM(amount * price) as revenue
            FROM receipts
            GROUP BY item, category
            ORDER BY revenue DESC
            LIMIT 10
        """)
        rows = cur.fetchall()
        with open('top_items.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['item', 'category', 'sold', 'revenue'])
            writer.writerows(rows)
        print("✅ top_items.csv создан")

        cur.close()
        conn.close()

        print("\n🎉 Все файлы созданы в папке проекта!")
        print("📁 Файлы:")
        print("   - receipts_full.csv (все данные)")
        print("   - shop_stats.csv (статистика по магазинам)")
        print("   - category_stats.csv (статистика по категориям)")
        print("   - top_items.csv (топ-10 товаров)")

    except Exception as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    export_to_csv()