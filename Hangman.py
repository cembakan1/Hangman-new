import os
import random
from tkinter import *
from tkinter.messagebox import *

class AdamOyun():

    __kelimeler = []
    __font = "Times 15"

    __sayac=0

    __adamDurumu = ["""
       +-----+
       |        |
                |
                |
    _____  |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
                |
    _____  |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
       |        |
    _____  |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
      /|        |
    _____  |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
    _____  |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
    _/___   |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
   _/_\_     |
     |     |     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
   _/_\_     |
     |     \     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
   _/_\_     |
     /     \     |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
   _/_\      |
     /     _  |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
    _/ \       |
     /   _ _  |
    =========""", """
       +-----+
       |        |
      O       |
      /|\       |
      / \       |
     ___     |
    =========""",]

    def __init__(self, dosyaAdi):
        
        self.dosyaAdi = dosyaAdi #Kelimelerin bulunduðu dosyanýn adý alýnýyor.
        self.anaPencereYap()
        self.kelimeAyarla()        
        self.anaPencereNesneleri()

        self.anaPencere.mainloop() 

    def dosyaAc(self):
        try:
            dsy = open( os.getcwd() + os.sep + self.dosyaAdi, "r" )
            return dsy
        except:
            return False

    def anaPencereYap(self):
        self.anaPencere = Tk()
        self.anaPencere.title("Tkinter Adam Asmaca Oyunu (Tkinter Hangman Game)")
        self.anaPencere.geometry("600x300+200+200")
        self.anaPencere.resizable(width=False, height=FALSE)

        dsy = self.dosyaAc()

        if dsy:#Dosya açýlýrsa kelimeleri dosyadan alýp listeye aktaracak
            for kelime in dsy:
                self.__kelimeler.append(kelime)
        else:
            showerror("Hata", "Kelimelerin bulunduðu {} dosyasý bulunamýyor :(\n Bu yüzden oyun kapatýlýyor.".format(self.dosyaAdi))
            self.anaPencere.destroy()
    
    def anaPencereNesneleri(self):

        menu1 = Menu(self.anaPencere)
        self.anaPencere.config( menu = menu1 )

        menuSecenekler = Menu(menu1, tearoff = 0)
        menu1.add_cascade(label = "Seçenekler", menu = menuSecenekler)
        menuSecenekler.add_command(label = "Ekraný Temizle", command = self.ekranTemizle)
        menuSecenekler.add_command(label = "Ýpucu Al", command = self.ipucuAl)
        menuSecenekler.add_command(label = "Yeni Oyun", command = self.yeniOyun)
        menuSecenekler.add_command(label = "Dosya Yükle", command = self.dosyaYukle)

        menuBilgilendirme=Menu(menu1,tearoff = 0)
        menu1.add_cascade(label="Bilgilendirme", menu = menuBilgilendirme)
        menuBilgilendirme.add_command(label= "Açýklamalar", command=self.acikla)
        menuBilgilendirme.add_command(label= "Hakkýmda", command=self.hakkimda)

        self.etiketAdam = Label(self.anaPencere, text = self.__adamDurumu[self.__sayac], font = "Times 17")
        etiketAciklama = Label(self.anaPencere,text="Kelimeyi aþaðýdaki\nkutucuða yazýnýz", font = "Times 13")

        self.girisKullanici = Entry()

        buttonOnay = Button(self.anaPencere,text="Kararý Onayla", command = self.degerlendir, font = self.__font)

        self.listBoxDurum = Listbox(self.anaPencere, width = 47, height = 17)
        

        self.etiketAdam.place(relx=0.005,rely=0.2)

        etiketAciklama.place(relx=0.28,rely=0.05)
        self.girisKullanici.place(relx=0.28,rely=0.25)
        buttonOnay.place(relx=0.28,rely=0.35)

        self.listBoxDurum.place(relx=0.52,rely=0.05)

    def ekranTemizle(self):
        self.girisKullanici.delete(0,END)
        self.listBoxDurum.delete(0,END)

    def ipucuAl(self):
        showinfo("Ýpucu","Sadece bir ipucu verilebilir\n\nÝlk harfi {}".format(self.__kelimeler[self.indeks].strip("\n")[0]))

    def yeniOyun(self):
        self.kelimeAyarla()
        self.ekranTemizle()
        self.__sayac=0
        self.etiketAdam["text"] = self.__adamDurumu[self.__sayac]

    def kelimeAyarla(self):
        self.indeks=random.randrange(len(self.__kelimeler))

    def hakkimda(self):
        showinfo("Hakkýmda","Saffet Murat tarafýndan yapýldý\n(Created by: Saffet Murat)\n\n{}\n\n{}".format("https://trmsma.wordpress.com","https://github.com/saffetmurat"))

    def acikla(self):
        aciklamaMetni = """    Adam Asmaca Oyunu(Hangman Game), dosyadan aldýðý kelimeler arasýndan rastgele bir tanesini seçer.
    Varsayýlan olarak çalýþma dizininde bulunan iller.csv dosyasýndaki illeri alýr. Yani varsayýlan olarak bu oyunda illerden birini bulmaný istiyor.
    Ýstersen iller.csv dosyasý yerine çalýþma dizinine koyacaðýn baþka bir csv türündeki dosyadan kelimeleri çekip bunlardan birini sana sorabilir.
    Bunun için dosyanýn adýný uzantýsýyla birlikte vermen yeterlidir.
    Oyun büyük-küçük harflere karþý duyarlýdýr."""
        showinfo("Açýklamalar", aciklamaMetni)

    def dosyaYukle(self):
        self.pencere = Tk()
        self.pencere.title("Adam Asmaca Oyunu(Hangman Game) Dosya Yükleme Kýsmý")
        self.pencere.geometry("600x50+200+200")
        self.pencere.resizable(width=FALSE,height=FALSE)

        etiketDosyaAd = Label(self.pencere, text = "Yükleyeceðiniz Dosyanýn Adýný Uzantýsýyla giriniz =>")
        
        self.girisDosya = Entry(self.pencere, width = 20)

        buttonYukle = Button(self.pencere, text = "Dosyayý Yükle", width = 30, command = self.dosyaAlma)

        etiketDosyaAd.pack(side = LEFT, padx=11)
        self.girisDosya.pack(side = LEFT, padx=11)
        buttonYukle.pack(side = LEFT, padx=11)

        self.pencere.mainloop()

    def dosyaAlma(self):

        geciciDosyaAdi , self.dosyaAdi = self.dosyaAdi, self.girisDosya.get()

        dsy = self.dosyaAc()

        if dsy:#Dosya açýlýrsa kelimeleri dosyadan alýp listeye aktaracak
            self.__kelimeler = []#Yeni kelimeler ekleneceði için deðiþkenin içi boþaltýlýyor.
            for kelime in dsy:
                self.__kelimeler.append(kelime)
            showinfo("Bilgilendirme","Dosyadaki kelimeler baþarýyla Yüklendi!\n\nOyun bu kelimelere göre ayarlandý!")
            self.yeniOyun()
        else:
            self.dosyaAdi = geciciDosyaAdi #bu þekilde ilgili dosya yüklenmemiþse eski dosya adý tutulmaya devam edilecektir.
            showerror("Hata", "Yüklemeye çalýþtýðýnýz {} adlý dosya, programýn çalýþma dizininde bulunamadý !".format(self.girisDosya.get()))
            showwarning("Uyarý", "Lütfen\n1) Dosyanýn doðru yerde olup olmadýðýný kontrol ediniz!\n2) Dosyanýn adýný doðru girdiðinizden emin olunuz! ")
            showinfo("Bilgilendirme","Ýlgili dosya yüklenemediði için eski verilerle oyuna devam edilecektir !")

        self.pencere.destroy()

    def degerlendir(self):
        girilen = self.girisKullanici.get()

        if girilen == "":
            showinfo("Uyarý","Herhangi bir þey girmediniz!")

        else :

            if girilen == self.__kelimeler[self.indeks].strip("\n"):
                showinfo("Tebrikler","Doðru cevap olan \'{}\' kelimesini buldunuz :)".format(girilen))
                showinfo("Bilgilendirme","Yeni oyun ayarlanýyor...")
                self.yeniOyun()
                return True

            elif girilen in self.__kelimeler[self.indeks].strip("\n"):
                self.listBoxDurum.insert(0,"Girdiðin bu \"{}\" kelimesi aranan cevabýn içinde var ".format(girilen))

            else:
                self.listBoxDurum.insert(0,"En son bu kelimeyi girdin => {}".format(girilen))

            self.__sayac += 1
            self.etiketAdam["text"] = self.__adamDurumu[self.__sayac]               

        if self.__sayac == (len(self.__adamDurumu)-1):
            self.__sayac=0 
            showinfo("bilgilendirme","Bilemedin doðru cevap => {}".format(self.__kelimeler[self.indeks]))
            showinfo("Bilgilendirme","Yeni oyun ayarlanýyor")
            self.yeniOyun()


if __name__ == "__main__":
    dosyaAdi = "iller.csv"
    oyun = AdamOyun(dosyaAdi)
