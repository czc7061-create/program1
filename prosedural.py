# Pendekatan Prosedural

def hitung_luas_persegi(sisi):
    """Menghitung luas persegi."""
    return sisi * sisi


def hitung_keliling_persegi(sisi):
    """Menghitung keliling persegi."""
    return 4 * sisi


# Pemanggilan fungsi
def main():
    sisi = 5

    # Validasi sisi
    if sisi <= 0:
        print("Sisi harus bernilai positif!")
        return

    luas = hitung_luas_persegi(sisi)
    keliling = hitung_keliling_persegi(sisi)

    print(f"Luas persegi : {luas}")
    print(f"Keliling persegi : {keliling}")


# Eksekusi program
if __name__ == "__main__":
    main()
