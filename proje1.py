
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk, ImageFilter, ImageOps, ImageEnhance, ImageDraw
import numpy as np

# Ana pencere
pencere = tk.Tk()
pencere.title("FotoPiksel")
pencere.geometry("1000x850")
pencere.configure(bg="#1c2735")

# Fotoğraf değişkenleri
resim = None
orijinal = None
foto = None
ayar_resmi = None


# Fotoğrafı ekranda gösterme
def goster():
    global foto

    if resim is not None:
        goruntu = resim.copy()

        # Fotoğrafı ekrana sığdır
        en = goruntu.width
        boy = goruntu.height

        oran = min(750 / en, 450 / boy)

        yeni_en = int(en * oran)
        yeni_boy = int(boy * oran)

        goruntu = goruntu.resize((yeni_en, yeni_boy))

        foto = ImageTk.PhotoImage(goruntu)
        foto_alani.config(image=foto, text="")


# Fotoğraf açma
def ac():
    global resim, orijinal, ayar_resmi

    dosya = filedialog.askopenfilename(
        filetypes=[("Resim Dosyaları", "*.jpg *.png *.jpeg")]
    )

    if dosya:
        resim = Image.open(dosya).convert("RGB")
        orijinal = resim.copy()
        ayar_resmi = resim.copy()

        parlaklik.set(100)
        kontrast.set(100)

        goster()


# Sıfırlama
def sifirla():
    global resim, ayar_resmi

    if orijinal is not None:
        resim = orijinal.copy()
        ayar_resmi = resim.copy()

        parlaklik.set(100)
        kontrast.set(100)

        goster()


# Döndürme
def dondur():
    global resim, ayar_resmi

    if resim is not None:
        resim = resim.rotate(90, expand=True)
        ayar_resmi = resim.copy()
        goster()


# Aynalama
def aynala():
    global resim, ayar_resmi

    if resim is not None:
        resim = ImageOps.mirror(resim)
        ayar_resmi = resim.copy()
        goster()


# Gri tonlama
def gri():
    global resim, ayar_resmi

    if resim is not None:
        resim = ImageOps.grayscale(resim).convert("RGB")
        ayar_resmi = resim.copy()
        goster()


# Negatif
def negatif():
    global resim, ayar_resmi

    if resim is not None:
        resim = ImageOps.invert(resim)
        ayar_resmi = resim.copy()
        goster()


# Sepya
def sepya():
    global resim, ayar_resmi

    if resim is not None:
        gri_resim = ImageOps.grayscale(resim)
        resim = ImageOps.colorize(
            gri_resim,
            black="#382414",
            white="#f5deb3"
        )

        ayar_resmi = resim.copy()
        goster()


# Bulanıklaştırma
def bulanik():
    global resim, ayar_resmi

    if resim is not None:
        resim = resim.filter(ImageFilter.GaussianBlur(3))
        ayar_resmi = resim.copy()
        goster()


# Keskinleştirme
def keskinlestir():
    global resim, ayar_resmi

    if resim is not None:
        resim = resim.filter(ImageFilter.SHARPEN)
        ayar_resmi = resim.copy()
        goster()


# Parlaklık ve kontrast
def ayarla(deger=None):
    global resim

    if ayar_resmi is not None:

        p = parlaklik.get() / 100
        k = kontrast.get() / 100

        yeni = ImageEnhance.Brightness(ayar_resmi)
        yeni = yeni.enhance(p)

        yeni = ImageEnhance.Contrast(yeni)
        resim = yeni.enhance(k)

        goster()


# Sobel kenar bulma
def sobel():
    global resim, ayar_resmi

    if resim is not None:

        # Fotoğrafı gri tona çevir
        gri_resim = np.array(
            ImageOps.grayscale(resim),
            dtype=float
        )

        # Yatay kenar çekirdeği
        Gx = np.array([
            [-1, 0, 1],
            [-2, 0, 2],
            [-1, 0, 1]
        ])

        # Dikey kenar çekirdeği
        Gy = np.array([
            [-1, -2, -1],
            [0, 0, 0],
            [1, 2, 1]
        ])

        yukseklik, genislik = gri_resim.shape

        gx = np.zeros_like(gri_resim)
        gy = np.zeros_like(gri_resim)

        # Görüntünün kenarlarına boşluk ekle
        resim_kenar = np.pad(gri_resim, 1)

        # 3x3 çekirdeği görüntü üzerinde gezdir
        for i in range(3):
            for j in range(3):

                bolge = resim_kenar[
                    i:i + yukseklik,
                    j:j + genislik
                ]

                gx += Gx[i, j] * bolge
                gy += Gy[i, j] * bolge

        # Kenar değerlerini hesapla
        kenarlar = np.sqrt(gx ** 2 + gy ** 2)

        # Değerleri 0-255 arasına getir
        if kenarlar.max() > 0:
            kenarlar = kenarlar / kenarlar.max() * 255

        kenarlar = np.uint8(kenarlar)

        resim = Image.fromarray(kenarlar).convert("RGB")

        ayar_resmi = resim.copy()

        goster()


# Fotoğrafa yazı ekleme
def damga():
    global resim, ayar_resmi

    if resim is not None:

        yazi = simpledialog.askstring(
            "Damga Ekle",
            "Yazmak istediğiniz metni girin:"
        )

        if yazi:
            yeni = resim.copy()
            cizim = ImageDraw.Draw(yeni)

            cizim.text(
                (20, 20),
                yazi,
                fill="red"
            )

            resim = yeni
            ayar_resmi = resim.copy()

            goster()


# Fotoğraf kaydetme
def kaydet():
    if resim is not None:

        dosya = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")]
        )

        if dosya:
            resim.save(dosya)
            messagebox.showinfo("Bilgi", "Fotoğraf kaydedildi!")


# Başlık
baslik = tk.Label(
    pencere,
    text="FOTOPİKSEL",
    font=("Arial", 22, "bold"),
    bg="#1c2735",
    fg="white"
)
baslik.pack(pady=10)


# Fotoğraf alanı
foto_alani = tk.Label(
    pencere,
    text="Fotoğraf açmak için Aç butonuna basın",
    bg="#101820",
    fg="white",
    width=90,
    height=25
)
foto_alani.pack(pady=10)


# Dosya butonları
dosya_alani = tk.Frame(pencere, bg="#1c2735")
dosya_alani.pack(pady=5)


tk.Button(dosya_alani, text="Aç", command=ac, width=10).pack(side="left", padx=4)
tk.Button(dosya_alani, text="Sıfırla", command=sifirla, width=10).pack(side="left", padx=4)
tk.Button(dosya_alani, text="Döndür", command=dondur, width=10).pack(side="left", padx=4)
tk.Button(dosya_alani, text="Aynala", command=aynala, width=10).pack(side="left", padx=4)
tk.Button(dosya_alani, text="Kaydet", command=kaydet, width=10).pack(side="left", padx=4)


# Filtre butonları
filtre_alani = tk.LabelFrame(
    pencere,
    text="Fotoğraf Filtreleri",
    bg="#1c2735",
    fg="white"
)
filtre_alani.pack(pady=10)

tk.Button(filtre_alani, text="Gri", command=gri, width=12).grid(row=0, column=0, padx=4, pady=5)
tk.Button(filtre_alani, text="Sepya", command=sepya, width=12).grid(row=0, column=1, padx=4, pady=5)
tk.Button(filtre_alani, text="Negatif", command=negatif, width=12).grid(row=0, column=2, padx=4, pady=5)
tk.Button(filtre_alani, text="Bulanık", command=bulanik, width=12).grid(row=0, column=3, padx=4, pady=5)
tk.Button(filtre_alani, text="Keskinleştir", command=keskinlestir, width=12).grid(row=0, column=4, padx=4, pady=5)


# Sobel butonu
sobel_alani = tk.LabelFrame(
    pencere,
    text="Görüntü İşleme",
    bg="#1c2735",
    fg="white"
)
sobel_alani.pack(pady=8)

tk.Button(
    sobel_alani,
    text="Kenar Bulma (Sobel)",
    command=sobel,
    bg="#2674a8",
    fg="white",
    width=25,
    height=2
).pack(padx=10, pady=8)


# Parlaklık ayarı
tk.Label(
    pencere,
    text="Parlaklık",
    bg="#1c2735",
    fg="white"
).pack()

parlaklik = tk.Scale(
    pencere,
    from_=0,
    to=200,
    orient="horizontal",
    command=ayarla,
    bg="#1c2735",
    fg="white",
    length=400
)
parlaklik.set(100)
parlaklik.pack()


# Kontrast ayarı
tk.Label(
    pencere,
    text="Kontrast",
    bg="#1c2735",
    fg="white"
).pack()

kontrast = tk.Scale(
    pencere,
    from_=0,
    to=200,
    orient="horizontal",
    command=ayarla,
    bg="#1c2735",
    fg="white",
    length=400
)
kontrast.set(100)
kontrast.pack()


# Damga butonu
tk.Button(
    pencere,
    text="Damga Ekle",
    command=damga,
    width=20
).pack(pady=10)


# Programı çalıştır
pencere.mainloop()
