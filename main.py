def main():
    print("=== Program Simulasi Pinjaman Online ===")
    print("1. Hitung Bunga Flat")
    print("2. Hitung Bunga Efektif")
    print("3. Hitung Denda Flat")
    print("4. Hitung Denda Tiered Rate (Dinamis per Minggu)")
    
    try:
        pilihan = int(input("Masukkan pilihan Anda (1/2/3/4): "))
    except ValueError:
        print("Harap masukkan angka yang valid.")
        return

    match pilihan:
        case 1:
            print("\n--- 1. Bunga Flat ---")
            pokok = float(input("Masukkan pokok pinjaman awal (Rp): "))
            bunga_tahun = float(input("Masukkan suku bunga per tahun (%): "))
            tenor_bulan = int(input("Masukkan tenor pinjaman (bulan): "))
            
            bunga_per_bulan = (pokok * (bunga_tahun / 100) * (tenor_bulan / 12)) / tenor_bulan
            total_bunga = bunga_per_bulan * tenor_bulan
            
            print(f"Beban bunga per bulan: Rp{bunga_per_bulan:,.2f}")
            print(f"Total bunga selama {tenor_bulan} bulan: Rp{total_bunga:,.2f}")

        case 2:
            print("\n--- 2. Bunga Efektif ---")
            pokok = float(input("Masukkan pokok pinjaman awal (Rp): "))
            bunga_tahun = float(input("Masukkan suku bunga per tahun (%): "))
            tenor_bulan = int(input("Masukkan tenor pinjaman (bulan): "))
            
            cicilan_pokok = pokok / tenor_bulan
            saldo_pokok = pokok
            total_bunga = 0
            
            print("\nRincian Bunga per Bulan:")
            for bulan in range(1, tenor_bulan + 1):
                bunga_bulan_ini = saldo_pokok * (bunga_tahun / 100) * (1 / 12)
                total_bunga += bunga_bulan_ini
                print(f"Bulan {bulan}: Rp{bunga_bulan_ini:,.2f} (Saldo Pokok: Rp{saldo_pokok:,.2f})")
                saldo_pokok -= cicilan_pokok
                
            print(f"\nTotal akumulasi bunga: Rp{total_bunga:,.2f}")

        case 3:
            print("\n--- 3. Denda Flat ---")
            angsuran = float(input("Masukkan jumlah angsuran bulanan (Rp): "))
            tarif_denda = float(input("Masukkan tarif denda per hari (%): "))
            hari_terlambat = int(input("Masukkan jumlah hari keterlambatan: "))
            
            total_denda = (tarif_denda / 100) * angsuran * hari_terlambat
            print(f"Total denda setelah {hari_terlambat} hari: Rp{total_denda:,.2f}")

        case 4:
            print("\n--- 4. Denda Tiered Rate (Dinamis per Minggu) ---")
            angsuran = float(input("Masukkan jumlah angsuran bulanan (Rp): "))
            hari_terlambat = int(input("Masukkan jumlah hari keterlambatan: "))
            
            # Menghitung total minggu keterlambatan (pembulatan ke atas)
            # Contoh: 10 hari berarti masuk ke minggu ke-2
            total_minggu = (hari_terlambat // 7) + (1 if hari_terlambat % 7 != 0 else 0)
            
            total_denda = 0
            sisa_hari = hari_terlambat
            
            print("\nMasukkan tarif denda harian untuk masing-masing minggu:")
            for minggu in range(1, total_minggu + 1):
                tarif_minggu_ini = float(input(f"Tarif denda hari untuk minggu ke-{minggu} (%): "))
                
                # Menentukan berapa hari dalam minggu ini yang terkena denda
                # Jika sisa hari lebih dari 7, maka full 7 hari. Jika tidak, pakai sisa harinya.
                hari_denda = 7 if sisa_hari >= 7 else sisa_hari
                
                denda_minggu_ini = (tarif_minggu_ini / 100) * angsuran * hari_denda
                total_denda += denda_minggu_ini
                
                print(f" -> Denda minggu ke-{minggu} ({hari_denda} hari): Rp{denda_minggu_ini:,.2f}")
                
                # Mengurangi sisa hari keterlambatan untuk iterasi minggu berikutnya
                sisa_hari -= hari_denda
                
            print(f"\nTotal denda bertingkat setelah {hari_terlambat} hari: Rp{total_denda:,.2f}")

        case _:
            print("Pilihan tidak valid. Silakan pilih 1, 2, 3, atau 4.")

if __name__ == "__main__":
    main()