def dev():
    while True:
        print("\nMenu")
        print("1. cek ganjil genap")
        print("2. luas persegi panjang")
        print("3. Exit")

        pilihan = input("Pilih menune bos: ")

        if pilihan == '1':
            while True:
                angka = int(input("Masukkan angkane bos: "))
                if angka % 2 == 0:
                    print("Genap")
                else:
                    print("Ganjil")

                lagi = input("Mau cek angka lainnya? (y/n): ")
                if lagi.lower() != 'y':
                    break

        elif pilihan == '2':
            panjang = int(input("Masukkan panjang persegi panjange bos: "))
            lebar = int(input("Masukkan lebar persegi panjange bos: "))
            luas = panjang * lebar
            print("Luas persegi panjang:", luas)

        elif pilihan == '3':
            print("Matur Suwun")
            break

        else:
            print("salah lek, jajal maneh")
            continue


dev()
