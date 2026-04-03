# Cloud Text Synchronization System

Bu proje, yerel bir Python masaüstü uygulaması ile Google Cloud Platform (GCP) üzerinde çalışan bir FastAPI sunucusu arasında güvenli metin senkronizasyonu sağlar.

## Klasör Yapısı
```text
/docs
  ├── PLAN.md           # Sistem mimarisi ve geliştirme rotası
  └── README.md         # Kurulum ve kullanım kılavuzu
/server
  ├── main.py           # FastAPI Uygulaması (Endpoint'ler)
  ├── database.py       # SQLite veritabanı işlemleri
  ├── requirements.txt  # Sunucu bağımlılıkları
  └── cloud_service.service # systemd servis yapılandırması
/client
  ├── app.py            # CustomTkinter GUI Uygulaması
  ├── api_client.py     # Sunucu ile HTTP haberleşme dosyası
  └── requirements.txt  # İstemci bağımlılıkları
```

## Sunucu Kurulumu (GCP VM)

1. Sunucunuza SSH erişimi sağlayın.
2. Proje dosyalarınızı (`/server` klasörü) makinenize yükleyin.
3. Gerekli kütüphaneleri kurun:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   python3 -m venv venv
   source venv/bin/activate
   pip install -r server/requirements.txt
   ```
4. API'yi test etmek için çalıştırın:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```
5. Servisi arkaplanda sürekli çalıştırmak için `cloud_service.service` dosyasını yapılandırın:
   ```bash
   sudo cp server/cloud_service.service /etc/systemd/system/cloud_sync.service
   sudo systemctl daemon-reload
   sudo systemctl enable cloud_sync
   sudo systemctl start cloud_sync
   ```

## İstemci Kurulumu (Desktop)

1. Masaüstü bilgisayarınızda Python yüklü olduğundan emin olun.
2. İstemci kütüphanelerini kurun:
   ```bash
   pip install customtkinter requests
   ```
3. Uygulamayı başlatın:
   ```bash
   cd client
   python app.py
   ```
> **Önemli:** `client/api_client.py` dosyasında bulunan `BASE_URL` değerini GCP VM'inizin dış (external) IP adresiyle değiştirmeyi unutmayın!
