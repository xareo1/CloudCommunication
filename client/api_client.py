import requests

# VM'in aktif IP adresini veya domainini buraya girmelisiniz.
# Lokal testler sırasında http://127.0.0.1:8000 kullanılabilir.
BASE_URL = "http://34.158.20.174:8000"

# Sunucuyla aynı olmalıdır.
API_KEY = "SUPER_SECRET_VM_KEY_2026"

HEADERS = {
    "X-API-KEY": API_KEY,
    "Content-Type": "application/json"
}

class ApiClient:
    @staticmethod
    def sync_data(content: str) -> bool:
        """
        Metin verisini bulut sunucusuna gönderir ve saklar.
        """
        try:
            url = f"{BASE_URL}/sync"
            payload = {"content": content}
            response = requests.post(url, json=payload, headers=HEADERS, timeout=5)
            
            if response.status_code == 200:
                print("Senkronizasyon başarılı!")
                return True
            else:
                print(f"Hata oluştu: {response.status_code} - {response.text}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"Ağ veya bağlantı hatası oluştu: {e}")
            return False

    @staticmethod
    def fetch_data() -> str:
        """
        Bulut sunucusunda kalıcı olarak saklanan metni getirir.
        """
        try:
            url = f"{BASE_URL}/fetch"
            response = requests.get(url, headers=HEADERS, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"Veri başarıyla çekildi. (Son güncellenme: {data.get('updated_at')})")
                return data.get("content", "")
            else:
                print(f"Veri çekme hatası: {response.status_code} - {response.text}")
                return ""
        except requests.exceptions.RequestException as e:
            print(f"Ağ veya bağlantı hatası oluştu: {e}")
            return "Bağlantı hatası: Bulut sunucusuna ulaşılamadı."
