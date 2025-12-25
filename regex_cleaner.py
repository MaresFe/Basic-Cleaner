import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import re


# Global değişkenler
window = None
input_text = None
pattern_entry = None
replace_entry = None
output_text = None
status_label = None
operation_var = None


def dosya_ac():
    """Dosya seçme penceresini açar ve içeriği metin alanına yükler"""
    dosya_yolu = filedialog.askopenfilename(
        title="Metin Dosyası Seç",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    
    if dosya_yolu:
        try:
            with open(dosya_yolu, 'r', encoding='utf-8') as dosya:
                icerik = dosya.read()
                input_text.delete(1.0, tk.END)
                input_text.insert(1.0, icerik)
                durum_guncelle(f"Dosya yüklendi: {dosya_yolu}")
        except Exception as hata:
            messagebox.showerror("Hata", f"Dosya açılamadı: {str(hata)}")


def metni_temizle():
    """Giriş metnini temizler"""
    input_text.delete(1.0, tk.END)
    durum_guncelle("Metin temizlendi")


def sonucu_temizle():
    """Çıkış metnini temizler"""
    output_text.delete(1.0, tk.END)
    durum_guncelle("Sonuç temizlendi")


def durum_guncelle(mesaj):
    """Alt kısımdaki durum mesajını günceller"""
    status_label.config(text=mesaj)


def regex_isle():
    """Ana işlem fonksiyonu - Regex işlemlerini yapar"""
    # Metin al
    metin = input_text.get(1.0, tk.END).strip()
    
    # Metin kontrolü
    if not metin:
        messagebox.showwarning("Uyarı", "Lütfen önce metin girin veya dosya yükleyin!")
        return
    
    # Regex deseni al
    desen = pattern_entry.get().strip()
    
    # Desen kontrolü
    if not desen:
        messagebox.showwarning("Uyarı", "Lütfen bir regex deseni girin!")
        return
    
    # Hangi işlem seçilmiş
    islem = operation_var.get()
    
    # Regex'i dene (geçerli mi?)
    try:
        re.compile(desen)
    except re.error as hata:
        messagebox.showerror("Regex Hatası", f"Geçersiz regex deseni:\n{str(hata)}")
        return
    
    # İşleme göre sonuç üret
    try:
        if islem == "Bul":
            sonuc = bul_islemi(metin, desen)
        elif islem == "Sil":
            sonuc = sil_islemi(metin, desen)
        elif islem == "Değiştir":
            sonuc = degistir_islemi(metin, desen)
        else:
            sonuc = "Lütfen bir işlem seçin!"
        
        # Sonucu göster
        output_text.delete(1.0, tk.END)
        output_text.insert(1.0, sonuc)
        durum_guncelle(f"İşlem tamamlandı: {islem}")
        
    except Exception as hata:
        messagebox.showerror("Hata", f"İşlem sırasında hata oluştu:\n{str(hata)}")


def bul_islemi(metin, desen):
    """Regex desenine uyan kısımları bulur ve listeler"""
    eslesme = re.findall(desen, metin)
    
    if not eslesme:
        return "❌ Eşleşme bulunamadı!"
    
    # Eşleşmeleri numaralandırarak göster
    sonuc = f"✅ {len(eslesme)} adet eşleşme bulundu:\n\n"
    
    for i, es in enumerate(eslesme, 1):
        sonuc += f"{i}. {es}\n"
    
    # Orijinal metinde vurgula
    sonuc += "\n" + "="*50 + "\n"
    sonuc += "METİN İÇİNDE VURGULANMIŞ HALİ:\n"
    sonuc += "="*50 + "\n\n"
    
    # Eşleşmeleri *** arasına al
    vurgulu_metin = re.sub(desen, lambda m: f"***{m.group()}***", metin)
    sonuc += vurgulu_metin
    
    return sonuc


def sil_islemi(metin, desen):
    """Regex desenine uyan kısımları siler"""
    # Kaç eşleşme var?
    eslesme = re.findall(desen, metin)
    eslesme_sayisi = len(eslesme)
    
    # Eşleşmeleri sil
    temiz_metin = re.sub(desen, '', metin)
    
    # Sonuç mesajı
    if eslesme_sayisi == 0:
        return "❌ Silinecek eşleşme bulunamadı!\n\nORİJİNAL METİN:\n" + metin
    
    sonuc = f"✅ {eslesme_sayisi} adet eşleşme silindi!\n\n"
    sonuc += "SİLİNEN KISIMLAR:\n"
    for i, es in enumerate(eslesme, 1):
        sonuc += f"{i}. {es}\n"
    
    sonuc += "\n" + "="*50 + "\n"
    sonuc += "TEMİZLENMİŞ METİN:\n"
    sonuc += "="*50 + "\n\n"
    sonuc += temiz_metin
    
    return sonuc


def degistir_islemi(metin, desen):
    """Regex desenine uyan kısımları başka metinle değiştirir"""
    # Değiştirilecek metni al
    yeni_metin = replace_entry.get()
    
    # Kaç eşleşme var?
    eslesme = re.findall(desen, metin)
    eslesme_sayisi = len(eslesme)
    
    # Değiştir
    degismis_metin = re.sub(desen, yeni_metin, metin)
    
    # Sonuç mesajı
    if eslesme_sayisi == 0:
        return "❌ Değiştirilecek eşleşme bulunamadı!\n\nORİJİNAL METİN:\n" + metin
    
    sonuc = f"✅ {eslesme_sayisi} adet eşleşme '{yeni_metin}' ile değiştirildi!\n\n"
    sonuc += "DEĞİŞTİRİLEN KISIMLAR:\n"
    for i, es in enumerate(eslesme, 1):
        sonuc += f"{i}. {es} → {yeni_metin}\n"
    
    sonuc += "\n" + "="*50 + "\n"
    sonuc += "DEĞİŞTİRİLMİŞ METİN:\n"
    sonuc += "="*50 + "\n\n"
    sonuc += degismis_metin
    
    return sonuc


def sonucu_kaydet():
    """Sonuç metnini dosyaya kaydeder"""
    sonuc = output_text.get(1.0, tk.END).strip()
    
    if not sonuc:
        messagebox.showwarning("Uyarı", "Kaydedilecek sonuç yok!")
        return
    
    dosya_yolu = filedialog.asksaveasfilename(
        title="Sonucu Kaydet",
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    
    if dosya_yolu:
        try:
            with open(dosya_yolu, 'w', encoding='utf-8') as dosya:
                dosya.write(sonuc)
            messagebox.showinfo("Başarılı", f"Sonuç kaydedildi:\n{dosya_yolu}")
            durum_guncelle(f"Dosya kaydedildi: {dosya_yolu}")
        except Exception as hata:
            messagebox.showerror("Hata", f"Dosya kaydedilemedi: {str(hata)}")


def ornek_yukle():
    """Örnek metin ve regex yükler"""
    ornek_metin = """John Doe: 555-1234, email: john@example.com
Jane Smith: 555-5678, email: jane@test.com
Bob Johnson: 555-9012, email: bob123@demo.org
Alice Brown: 555-3456, email: alice.brown@work.net

Sipariş #12345 - Tarih: 2024-01-15
Sipariş #67890 - Tarih: 2024-02-20
Sipariş #11111 - Tarih: 2024-03-10

Web sitesi: https://example.com
Web sitesi: http://test.org
FTP: ftp://files.example.com
"""
    
    input_text.delete(1.0, tk.END)
    input_text.insert(1.0, ornek_metin)
    
    # Örnek regex: Email adresleri
    pattern_entry.delete(0, tk.END)
    pattern_entry.insert(0, r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
    
    durum_guncelle("Örnek metin ve regex yüklendi (Email adresleri bulma)")
    
    messagebox.showinfo(
        "Örnek Yüklendi",
        "Örnek metin ve email adresi regex'i yüklendi!\n\n"
        "Diğer örnekler:\n"
        "• Telefon: r'\\d{3}-\\d{4}'\n"
        "• Sipariş No: r'#\\d+'\n"
        "• URL: r'https?://[^\\s]+'\n\n"
        "İşlem seçip 'İşlemi Uygula' butonuna basın!"
    )


def arayuz_olustur():
    """Ana pencereyi ve tüm arayüz elemanlarını oluşturur"""
    global window, input_text, pattern_entry, replace_entry, output_text, status_label, operation_var
    
    # Ana pencere
    window = tk.Tk()
    window.title("Regex Metin Temizleyici")
    window.geometry("1000x700")
    window.resizable(True, True)
    
    # Başlık
    baslik = tk.Label(
        window,
        text="🔍 REGEX METİN TEMİZLEYİCİ",
        font=("Arial", 16, "bold"),
        bg="#2c3e50",
        fg="white",
        pady=10
    )
    baslik.pack(fill=tk.X)
    
    # Üst butonlar frame
    ust_frame = tk.Frame(window, pady=10)
    ust_frame.pack(fill=tk.X, padx=10)
    
    tk.Button(
        ust_frame,
        text="📂 Dosya Aç",
        command=dosya_ac,
        bg="#3498db",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        ust_frame,
        text="🗑️ Metni Temizle",
        command=metni_temizle,
        bg="#e74c3c",
        fg="white",
        font=("Arial", 10),
        padx=10,
        pady=5
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        ust_frame,
        text="📝 Örnek Yükle",
        command=ornek_yukle,
        bg="#9b59b6",
        fg="white",
        font=("Arial", 10),
        padx=10,
        pady=5
    ).pack(side=tk.LEFT, padx=5)
    
    # Giriş metin alanı
    input_frame = tk.Frame(window)
    input_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    tk.Label(
        input_frame,
        text="GİRİŞ METNİ (dosyadan yükleyin veya buraya yazın):",
        font=("Arial", 10, "bold")
    ).pack(anchor=tk.W)
    
    input_text = scrolledtext.ScrolledText(
        input_frame,
        height=10,
        font=("Courier New", 10),
        wrap=tk.WORD,
        bg="#ecf0f1"
    )
    input_text.pack(fill=tk.BOTH, expand=True)
    
    # Regex ayarları frame
    ayar_frame = tk.Frame(window, bg="#34495e", pady=10)
    ayar_frame.pack(fill=tk.X, padx=10, pady=5)
    
    # Regex pattern
    pattern_container = tk.Frame(ayar_frame, bg="#34495e")
    pattern_container.pack(fill=tk.X, padx=10, pady=5)
    
    tk.Label(
        pattern_container,
        text="REGEX DESENİ:",
        font=("Arial", 10, "bold"),
        bg="#34495e",
        fg="white"
    ).pack(side=tk.LEFT, padx=5)
    
    pattern_entry = tk.Entry(
        pattern_container,
        font=("Courier New", 11),
        bg="white",
        width=50
    )
    pattern_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
    
    # Replace text
    replace_container = tk.Frame(ayar_frame, bg="#34495e")
    replace_container.pack(fill=tk.X, padx=10, pady=5)
    
    tk.Label(
        replace_container,
        text="YENİ METİN (Değiştir için):",
        font=("Arial", 10, "bold"),
        bg="#34495e",
        fg="white"
    ).pack(side=tk.LEFT, padx=5)
    
    replace_entry = tk.Entry(
        replace_container,
        font=("Courier New", 11),
        bg="white",
        width=50
    )
    replace_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
    
    # İşlem seçimi
    islem_container = tk.Frame(ayar_frame, bg="#34495e")
    islem_container.pack(fill=tk.X, padx=10, pady=5)
    
    tk.Label(
        islem_container,
        text="İŞLEM SEÇİN:",
        font=("Arial", 10, "bold"),
        bg="#34495e",
        fg="white"
    ).pack(side=tk.LEFT, padx=5)
    
    operation_var = tk.StringVar(value="Bul")
    
    tk.Radiobutton(
        islem_container,
        text="🔍 Bul",
        variable=operation_var,
        value="Bul",
        font=("Arial", 10),
        bg="#34495e",
        fg="white",
        selectcolor="#2c3e50"
    ).pack(side=tk.LEFT, padx=10)
    
    tk.Radiobutton(
        islem_container,
        text="🗑️ Sil",
        variable=operation_var,
        value="Sil",
        font=("Arial", 10),
        bg="#34495e",
        fg="white",
        selectcolor="#2c3e50"
    ).pack(side=tk.LEFT, padx=10)
    
    tk.Radiobutton(
        islem_container,
        text="🔄 Değiştir",
        variable=operation_var,
        value="Değiştir",
        font=("Arial", 10),
        bg="#34495e",
        fg="white",
        selectcolor="#2c3e50"
    ).pack(side=tk.LEFT, padx=10)
    
    # İşlem butonu
    tk.Button(
        ayar_frame,
        text="▶ İŞLEMİ UYGULA",
        command=regex_isle,
        bg="#27ae60",
        fg="white",
        font=("Arial", 12, "bold"),
        padx=20,
        pady=10
    ).pack(pady=10)
    
    # Çıkış metin alanı
    output_frame = tk.Frame(window)
    output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    tk.Label(
        output_frame,
        text="SONUÇ:",
        font=("Arial", 10, "bold")
    ).pack(anchor=tk.W)
    
    output_text = scrolledtext.ScrolledText(
        output_frame,
        height=10,
        font=("Courier New", 10),
        wrap=tk.WORD,
        bg="#d5f4e6"
    )
    output_text.pack(fill=tk.BOTH, expand=True)
    
    # Alt butonlar
    alt_frame = tk.Frame(window, pady=10)
    alt_frame.pack(fill=tk.X, padx=10)
    
    tk.Button(
        alt_frame,
        text="💾 Sonucu Kaydet",
        command=sonucu_kaydet,
        bg="#16a085",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5
    ).pack(side=tk.LEFT, padx=5)
    
    tk.Button(
        alt_frame,
        text="🗑️ Sonucu Temizle",
        command=sonucu_temizle,
        bg="#e67e22",
        fg="white",
        font=("Arial", 10),
        padx=10,
        pady=5
    ).pack(side=tk.LEFT, padx=5)
    
    # Durum çubuğu
    status_label = tk.Label(
        window,
        text="Hazır. Metin girin veya dosya yükleyin.",
        font=("Arial", 9),
        bg="#95a5a6",
        fg="white",
        anchor=tk.W,
        padx=10,
        pady=5
    )
    status_label.pack(fill=tk.X, side=tk.BOTTOM)
    
    # Pencereyi başlat
    window.mainloop()


# Program buradan başlar
if __name__ == "__main__":
    arayuz_olustur()