import sqlite3
import os

DB_NAME = "sync_data.db"

def get_connection():
    """
    SQLite veritabanı bağlantısı sağlar.
    """
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """
    Veritabanı ve gerekli tabloları oluşturur.
    Eğer dosya yoksa, veritabanı dosyası yeniden yaratılacaktır.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Basit bir key-value senkronizasyon tablosu oluşturuyoruz.
    # Bu sistemde tek bir "current_text" değerini saklayacağız
    # ancak geçmiş veriyi de saklamak gerekirse tabloyu genişletebilirsiniz.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    
    # Eğer tablo boşsa, bir başlangıç verisi ekleyelim
    cursor.execute("SELECT COUNT(*) as count FROM messages")
    result = cursor.fetchone()
    if result["count"] == 0:
        cursor.execute("INSERT INTO messages (content) VALUES (?)", ("Buluttan ilk merhaba!",))
        conn.commit()
        
    conn.close()
