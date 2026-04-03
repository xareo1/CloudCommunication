import customtkinter as ctk
import threading
from api_client import ApiClient

# GUI genel ayarları
ctk.set_appearance_mode("System")  # Sistem temasına göre "Dark" veya "Light" yapar
ctk.set_default_color_theme("blue")  # Uygulama genel rengi


class CloudSyncApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("GCP Cloud Veri Senkronizasyonu")
        self.geometry("600x450")
        self.resizable(False, False)

        # Başlık
        self.title_label = ctk.CTkLabel(self, text="Bulut Senkronizasyon Formu", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.pack(pady=(20, 10))

        # Ana Text Area
        self.text_area = ctk.CTkTextbox(self, width=500, height=250, font=ctk.CTkFont(size=14))
        self.text_area.pack(pady=10)

        # Durum Butonu Altında Bir Label (Bildirimler İçin)
        self.status_label = ctk.CTkLabel(self, text="Hazır", text_color="gray")
        self.status_label.pack(pady=(5, 10))

        # Butonları yerleştireceğimiz Çerçeve (Frame)
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(pady=10)

        # Buluttan Getir Butonu
        self.fetch_btn = ctk.CTkButton(
            self.button_frame, 
            text="☁️ Buluttan Getir", 
            command=self.on_fetch_clicked,
            fg_color="#34aced", hover_color="#2781b3"
        )
        self.fetch_btn.grid(row=0, column=0, padx=20)

        # VM'e Kaydet Butonu
        self.sync_btn = ctk.CTkButton(
            self.button_frame, 
            text="💾 Buluta Kaydet (Sync)", 
            command=self.on_sync_clicked,
            fg_color="#2fcc71", hover_color="#208e4e"
        )
        self.sync_btn.grid(row=0, column=1, padx=20)
        
        # Uygulama açılışında veriyi otomatik çekme tetikleyicisi
        self.on_fetch_clicked()

    def update_status(self, message: str, color="white"):
        """ Arayüzdeki durum yazısını günceller. """
        self.status_label.configure(text=message, text_color=color)

    def on_sync_clicked(self):
        """ Buluta veri gönderir (Non-blocking). """
        current_text = self.text_area.get("1.0", ctk.END).strip()
        if not current_text:
            self.update_status("Uyarı: Gönderilecek bir metin yok!", color="yellow")
            return

        self.update_status("Buluta kaydediliyor...", color="lightblue")
        
        # Arayüzün donmaması için threading kullanıyoruz.
        threading.Thread(target=self._sync_task, args=(current_text,), daemon=True).start()

    def _sync_task(self, text):
        success = ApiClient.sync_data(text)
        if success:
            # Tkinter thread'inde güncelleme yapmak güvenlidir (CustomTkinter genelde affeder ama update metodunu kullanmak tavsiye edilir)
            self.after(0, self.update_status, "Başarılı: Veri VM'e kaydedildi!", "lightgreen")
        else:
            self.after(0, self.update_status, "Hata: Sunucuyla haberleşme başarısız oldu.", "red")

    def on_fetch_clicked(self):
        """ Buluttan veri çeker (Non-blocking). """
        self.update_status("Buluttan veri getiriliyor...", color="lightblue")
        
        threading.Thread(target=self._fetch_task, daemon=True).start()

    def _fetch_task(self):
        result_text = ApiClient.fetch_data()
        
        # Eğer sunucudan sorunsuz "string" döndüyse (hata loglu da olabilir string ama içeriği farklı)
        if result_text.startswith("Bağlantı hatası"):
            self.after(0, self.update_status, result_text, "red")
        else:
            self.after(0, self._update_text_area, result_text)
            self.after(0, self.update_status, "Başarılı: Buluttan en güncel veri getirildi.", "lightgreen")

    def _update_text_area(self, new_text):
        self.text_area.delete("1.0", ctk.END)
        self.text_area.insert("1.0", new_text)

if __name__ == "__main__":
    app = CloudSyncApp()
    app.mainloop()
