from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
import database

# Güvenlik için basit bir API_KEY tanımlıyoruz.
# Gerçek dünyada bu ".env" dosyasında tutulmalıdır.
SECRET_API_KEY = "SUPER_SECRET_VM_KEY_2026"

app = FastAPI(title="Cloud Sync API")

# Başlangıçta DB'yi kur/başlat
database.init_db()

# Request gövdesini tanımlıyoruz
class SyncRequest(BaseModel):
    content: str

# API Key doğrulama fonksiyonu
def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != SECRET_API_KEY:
        raise HTTPException(status_code=401, detail="Geçersiz API Anahtarı")
    return x_api_key

@app.post("/sync")
def sync_data(data: SyncRequest, api_key: str = Depends(verify_api_key)):
    """
    İstemciden gelen veriyi alır ve DB'de kayıtlı olan içeriği günceller.
    """
    conn = database.get_connection()
    cursor = conn.cursor()
    
    # Mevcut ID = 1 olan kaydı güncelliyoruz (Sadece 1 satır kullandığımızı varsayıyoruz)
    # Eğer birden fazla satır olmasını isteseydik INSERT kullanırdık.
    cursor.execute(
        "UPDATE messages SET content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = 1", 
        (data.content,)
    )
    conn.commit()
    conn.close()
    
    return {"status": "success", "message": "Veri başarıyla senkronize edildi."}

@app.get("/fetch")
def fetch_data(api_key: str = Depends(verify_api_key)):
    """
    Veritabanında kayıtlı olan son veriyi istemciye gönderir.
    """
    conn = database.get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT content, updated_at FROM messages WHERE id = 1")
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(status_code=404, detail="Veri bulunamadı.")
        
    return {
        "status": "success",
        "content": row["content"],
        "updated_at": row["updated_at"]
    }
