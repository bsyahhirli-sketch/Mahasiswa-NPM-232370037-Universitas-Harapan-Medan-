#Nama dan NPM: Basyar Arizaf Syahhirli (232370037)
class HitungDeret:

    def __init__(self, suku1, target, diff):
        self.suku1 = suku1
        self.target = target
        self.diff = diff

    def HitungSuku(self):
        Hasil = self.suku1 + (self.target - 1) * self.diff
        print ("Jumlah Suku ke-", self.target, "Adalah: ", Hasil)

suku1 = float(input("Berapa Jumlah Suku 1 ? : "))
target = float(input("Suku Berapa Yang Ingin Diketahui? : "))
diff = float(input("Berapa Jumlah Perbedaan Antar Suku?: "))
deret = HitungDeret (suku1, target, diff)
deret.HitungSuku()
