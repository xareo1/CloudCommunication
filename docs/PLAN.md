# Proje Planı: Cloud Communication System

## 1. Projenin Amacı ve Kapsamı
Yerel bilgisayardaki bir Python masaüstü uygulaması ile Google Cloud Platform (GCP) Sanal Makinesi (VM) üzerinde çalışan bir API arasında çift yönlü metin verisi senkronizasyonu sağlayan sistemin geliştirilmesi.

## 2. Sistem Mimarisi
- **Backend (Sunucu Tarafı):** Python, FastAPI, Uvicorn, SQLite3. Sunucuda RESTful API çalışacak ve veriler kalıcı olarak SQLite üzerinde saklanacaktır.
- **Frontend (İstemci Tarafı):** Python, CustomTkinter (Modern GUI), requests. Masaüstü uygulamasında kullanıcı işlemleri yönetilecektir.
- **Güvenlik:** Basit bir `X-API-KEY` başlığı (header) ile API endpoint'leri korunacaktır.
- **Süreklilik:** GCP VM kapansa ve yeniden başlasa bile API'nin otomatik olarak ayağa kalkması için systemd servisi kullanılacaktır.

## 3. Geliştirme Adımları
1. **Belgelendirme:** `docs/PLAN.md` ve `docs/README.md` dosyalarının oluşturulması (Tamamlandı).
2. **Sunucu Ortamının Hazırlanması:** Bağımlılıkların (`server/requirements.txt`) ve servis scriptinin (`server/cloud_service.service`) tanımlanması.
3. **Veritabanı Modülü:** SQLite veritabanı bağlantılarını ve tablo oluşturma işlevlerini içerecek `server/database.py` dosyasının yazılması.
4. **FastAPI Geliştirmesi:** `POST /sync` ve `GET /fetch` metodlarını içeren ana uygulamanın (`server/main.py`) kodlanması.
5. **İstemci Ağ Modülü:** API çağrılarını yönetecek `client/api_client.py` dosyasının oluşturulması.
6. **Masaüstü Uygulaması (GUI):** CustomTkinter ile kullanıcı dostu arayüzün (`client/app.py`) oluşturulması ve ağ modülü ile entegre edilmesi.

## 4. İleride Eklenebilecek Geliştirmeler (Opsiyonel)
- Birden fazla kullanıcıyı destekleyebilmek için JWT tabanlı Login mekanizması.
- SQLite yerine PostgreSQL kullanımı (GCP Cloud SQL desteği).
- İstemci tarafında verilerin uygulama kapalıyken bile çalışabilmesi için lokal bir SQLite önbelleği.
