#Nama dan NPM: Basyar Arizaf Syahhirli (232370037)
class diamond:
    def __init__(self, d1, d2, konstant):
        self.d1 = d1
        self.d2 = d2
        self.konstant = konstant

    def HitungLuas(self):
        Hasil = self.d1 * self.d2 / self.konstant
        print ("Luas Belah Ketupat Adalah: ", Hasil)

d1 = float(input("Masukan Diagonal 1: "))
d2 = float(input("Masukan Diagonal 2: "))
konstant = 2

hitung = diamond(d1, d2, konstant )
hitung.HitungLuas()
    
