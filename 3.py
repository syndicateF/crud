class Manusia:
    spesies = 'Homo sapiens'

    def __init__(self, nama):
        self.nama = nama

    def sapa(self):
        print(f'Halo, saya {self.nama} dari spesies {self.spesies}')

    @classmethod
    def ubah_spesies(cls, spesies_baru):
        cls.spesies = spesies_baru

    @staticmethod
    def definisi():
        return 'Manusia adalah makhluk hidup yang berpikir'

print('\n============= HOMO ============')
andi = Manusia('Andi')
budi = Manusia('Budi')

budi.sapa()
andi.sapa()
print('\n============= MUTAN ============')
Manusia.ubah_spesies('Mutan')
budi.sapa()
andi.sapa()

andi.spesies = 'Alien'
budi.spesies = 'Alien'

print('\n============= ALIEN ============')
budi.sapa()
andi.sapa()