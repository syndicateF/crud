class CRUDpy:
    def __init__(self):
        self.data = []
        self.next_id = 1

    def create(self, nama,email):
        item = {
            'id': self.next_id,
            'nama': nama,
            'email': email
        }
        self.data.append(item)
        self.next_id += 1
        print('\nbertambah')
        return item

    def read(self, id=None):
        if id is None:
            if not self.data:
                print('\nndada data')
                return []
            print('\nDaftar data')
            for item in self.data:
                print(f"\nID: {item['id']}, Nama: {item['nama']}, Email: {item['email']}")
            return self.data
        else:
            for item in self.data:
                if item['id'] == id:
                    print(f"\nData ditemukan: ID: {item['id']}, Nama: {item['nama']}, Email: {item['email']}")
                    return item
            print('\nData tidak ditemukan')
            return None

    def update(self, id, nama=None, email=None):
        for item in self.data:
            if item['id'] == id:
                if nama:
                    item['nama'] = nama
                if email:
                    item['email'] = email
            print('\nData tidak ditemukan')
            return None

    def delete(self, id):
        for i, item in enumerate(self.data):
            if item['id'] == id:
                hapus = self.data.pop(i)
                print('\nkehapus')
                return hapus
        print('\nndada')
        return None

def main():
    crud = CRUDpy()

    while True:
        print('\n=== CRUD PY ===')
        print('1. Create')
        print('2. Read')
        print('3. Update')
        print('4. Delete')
        print('q. Keluar')

        pilihan = input('\nPilih menu :')

        if pilihan == '1':
            nama = input('Masukkan nama : ')
            email = input('Masukkan email : ')
            crud.create(nama, email)

        elif pilihan == '2':
            crud.read()

        elif pilihan == '3':
            try:
                id = int(input('Masukkan id : '))
                nama = input('Masukkan nama baru (bisa kosong) : ')
                email = input('Kasi masuk email baru (bisa kosong) : ')
                update_crud = {}
                if nama.strip():
                    update_crud['nama'] = nama
                if email.strip():
                    update_crud['email'] = email

                crud.update(id, **update_crud)
            except ValueError:
                print('\nID Harus angka')

        elif pilihan == '4':
            try:
                id = int(input('Masukkan id yang mau dihapus : '))
                crud.delete(id)
            except ValueError:
                print('\nID Harus Angka')

        elif pilihan == 'q':
            print('\nTerima kasih!')
            break

        else:
            print('\nPilihan tidak valid!')

if __name__ == '__main__' :
    main()
