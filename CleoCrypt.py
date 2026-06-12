#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
-------------------------------------------------------------------
# Script untuk Enkripsi dan Dekripsi Pesan.
# Mendukung : Number, Alberti, Vigenere, Patriot, Playfair, Caesar.
-------------------------------------------------------------------
# Follow Me :
- [Twitt-X](https://x.com/ALIF101XL)
- [Instagram](https://instagram.com/alif101xl)
- [Facebook](https://facebook.com/ALIF101XL)
- [TikTok](https://tiktok.com/@alif101xl)
-------------------------------------------------------------------
"""

class CipherEncryptor:
    def __init__(self):
        # Alphabet normal
        self.alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        
        # Number Cipher
        self.number_plain = '0123456789'
        self.number_cipher = ['79', '65', '98', '92', '81', '90', '60', '89', '21', '65']
        
        # Alberti Cipher
        self.alberti_plain = self.alphabet
        self.alberti_cipher = 'DTKZLXYHAPISCWDTKZLXYHAPISCW'
        
        # Vigenere Cipher
        self.vigenere_plain = self.alphabet
        self.vigenere_cipher = 'LWSSQEKNMHBQTCBFGIKRVFQMMKY'
        
        # Patriot Cipher
        self.patriot_plain = self.alphabet
        self.patriot_cipher = ['88', '11', '20', '31', '18', '68', '15', '02', '68', '85', 
                               '61', '93', '23', '64', '35', '70', '00', '46', '40', '54', 
                               '52', '83', '42', '90', '46', '10']
        
        # Playfair Cipher
        self.playfair_plain = self.alphabet
        self.playfair_cipher = 'CPEBAKHLXPDZMSCSQXFGUVWYDU'  # Diperbaiki untuk 26 karakter
        
        # Caesar Cipher (shift 10)
        self.caesar_plain = self.alphabet
        self.caesar_cipher = 'KLMNOPQRSTUVWXYZABCDEFGHIJ'
        
    def number_encrypt(self, text):
        """Enkripsi menggunakan Number Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.number_plain:
                idx = int(char)
                result.append(self.number_cipher[idx])
            elif char.isalpha():
                result.append(char)  # Huruf tetap
            else:
                result.append(char)  # Karakter lain tetap
        return ' '.join(result)
    
    def number_decrypt(self, text):
        """Dekripsi menggunakan Number Cipher"""
        result = []
        parts = text.split()
        for part in parts:
            if part in self.number_cipher:
                idx = self.number_cipher.index(part)
                result.append(str(idx))
            else:
                result.append(part)
        return ''.join(result)
    
    def alberti_encrypt(self, text):
        """Enkripsi menggunakan Alberti Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.alberti_plain:
                idx = self.alberti_plain.index(char)
                result.append(self.alberti_cipher[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def alberti_decrypt(self, text):
        """Dekripsi menggunakan Alberti Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.alberti_cipher:
                idx = self.alberti_cipher.index(char)
                result.append(self.alberti_plain[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def vigenere_encrypt(self, text):
        """Enkripsi menggunakan Vigenere Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.vigenere_plain:
                idx = self.vigenere_plain.index(char)
                result.append(self.vigenere_cipher[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def vigenere_decrypt(self, text):
        """Dekripsi menggunakan Vigenere Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.vigenere_cipher:
                idx = self.vigenere_cipher.index(char)
                result.append(self.vigenere_plain[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def patriot_encrypt(self, text):
        """Enkripsi menggunakan Patriot Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.patriot_plain:
                idx = self.patriot_plain.index(char)
                result.append(self.patriot_cipher[idx])
            elif char.isdigit():
                result.append(char)
            else:
                result.append(char)
        return ' '.join(result)
    
    def patriot_decrypt(self, text):
        """Dekripsi menggunakan Patriot Cipher"""
        result = []
        parts = text.split()
        for part in parts:
            if part in self.patriot_cipher:
                idx = self.patriot_cipher.index(part)
                result.append(self.patriot_plain[idx])
            else:
                result.append(part)
        return ''.join(result)
    
    def playfair_encrypt(self, text):
        """Enkripsi menggunakan Playfair Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.playfair_plain:
                idx = self.playfair_plain.index(char)
                result.append(self.playfair_cipher[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def playfair_decrypt(self, text):
        """Dekripsi menggunakan Playfair Cipher"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.playfair_cipher:
                idx = self.playfair_cipher.index(char)
                result.append(self.playfair_plain[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def caesar_encrypt(self, text):
        """Enkripsi menggunakan Caesar Cipher (shift 10)"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.caesar_plain:
                idx = self.caesar_plain.index(char)
                result.append(self.caesar_cipher[idx])
            else:
                result.append(char)
        return ''.join(result)
    
    def caesar_decrypt(self, text):
        """Dekripsi menggunakan Caesar Cipher (shift 10)"""
        result = []
        text = text.upper()
        for char in text:
            if char in self.caesar_cipher:
                idx = self.caesar_cipher.index(char)
                result.append(self.caesar_plain[idx])
            else:
                result.append(char)
        return ''.join(result)


def main():
    """Fungsi utama untuk interaksi dengan user"""
    cipher = CipherEncryptor()
    
    print("=" * 60)
    print("PROGRAM ENKRIPSI & DEKRIPSI PESAN")
    print("=" * 60)
    
    while True:
        print("\n📋 MENU UTAMA :")
        print("1. Baca dari pesan.txt")
        print("2. Input pesan manual")
        print("3. Keluar")
        
        pilihan_awal = input("\nPilih opsi (1-3) : ").strip()
        
        if pilihan_awal == '3':
            print("Terima kasih! Program selesai...")
            break
        
        # Baca atau input pesan
        if pilihan_awal == '1':
            try:
                with open('pesan.txt', 'r', encoding='utf-8') as f:
                    pesan = f.read().strip()
                print(f"\n✓ Pesan dari file : {pesan}")
            except FileNotFoundError:
                print("❌ File pesan.txt tidak ditemukan!")
                continue
        elif pilihan_awal == '2':
            pesan = input("\nMasukkan pesan : ").strip()
        else:
            print("❌ Pilihan tidak valid!")
            continue
        
        if not pesan:
            print("❌ Pesan kosong!")
            continue
        
        # Pilih cipher
        print("\n🔐 PILIH METODE CIPHER :")
        print("1. Number Cipher")
        print("2. Alberti Cipher")
        print("3. Vigenere Cipher")
        print("4. Patriot Cipher")
        print("5. Playfair Cipher")
        print("6. Caesar Cipher")
        print("7. Enkripsi Semua Metode")
        
        pilihan_cipher = input("\nPilih cipher (1-7) : ").strip()
        
        # Pilih enkripsi atau dekripsi
        print("\n🔄 PILIH OPERASI :")
        print("1. Enkripsi")
        print("2. Dekripsi")
        
        pilihan_operasi = input("\nPilih operasi (1-2) : ").strip()
        is_encrypt = pilihan_operasi == '1'
        operasi = "ENKRIPSI" if is_encrypt else "DEKRIPSI"
        
        print(f"\n{'='*60}")
        print(f"Pesan asli : {pesan}")
        print(f"{'='*60}\n")
        
        # Proses sesuai pilihan cipher
        if pilihan_cipher == '1':
            if is_encrypt:
                hasil = cipher.number_encrypt(pesan)
            else:
                hasil = cipher.number_decrypt(pesan)
            print(f"Number Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '2':
            if is_encrypt:
                hasil = cipher.alberti_encrypt(pesan)
            else:
                hasil = cipher.alberti_decrypt(pesan)
            print(f"Alberti Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '3':
            if is_encrypt:
                hasil = cipher.vigenere_encrypt(pesan)
            else:
                hasil = cipher.vigenere_decrypt(pesan)
            print(f"Vigenere Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '4':
            if is_encrypt:
                hasil = cipher.patriot_encrypt(pesan)
            else:
                hasil = cipher.patriot_decrypt(pesan)
            print(f"Patriot Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '5':
            if is_encrypt:
                hasil = cipher.playfair_encrypt(pesan)
            else:
                hasil = cipher.playfair_decrypt(pesan)
            print(f"Playfair Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '6':
            if is_encrypt:
                hasil = cipher.caesar_encrypt(pesan)
            else:
                hasil = cipher.caesar_decrypt(pesan)
            print(f"Caesar Cipher ({operasi}) :")
            print(f"Hasil : {hasil}\n")
        
        elif pilihan_cipher == '7':
            print("ENKRIPSI SEMUA METODE :\n")
            hasil_number = cipher.number_encrypt(pesan)
            hasil_alberti = cipher.alberti_encrypt(pesan)
            hasil_vigenere = cipher.vigenere_encrypt(pesan)
            hasil_patriot = cipher.patriot_encrypt(pesan)
            hasil_playfair = cipher.playfair_encrypt(pesan)
            hasil_caesar = cipher.caesar_encrypt(pesan)
            
            print(f"1. Number Cipher   : {hasil_number}")
            print(f"2. Alberti Cipher  : {hasil_alberti}")
            print(f"3. Vigenere Cipher : {hasil_vigenere}")
            print(f"4. Patriot Cipher  : {hasil_patriot}")
            print(f"5. Playfair Cipher : {hasil_playfair}")
            print(f"6. Caesar Cipher   : {hasil_caesar}\n")
        
        else:
            print("❌ Pilihan tidak valid!")
            continue
        
        # Opsi simpan hasil
        simpan = input("Simpan hasil ke file? (y/n) : ").strip().lower()
        if simpan == 'y':
            nama_file = input("Nama file output (default : hasil_enkripsi.txt) : ").strip()
            if not nama_file:
                nama_file = "hasil_enkripsi.txt"
            
            try:
                with open(nama_file, 'w', encoding='utf-8') as f:
                    f.write(f"PESAN ASLI :\n{pesan}\n\n")
                    if pilihan_cipher == '7':
                        f.write("HASIL ENKRIPSI SEMUA METODE :\n")
                        f.write(f"1. Number Cipher   : {hasil_number}\n")
                        f.write(f"2. Alberti Cipher  : {hasil_alberti}\n")
                        f.write(f"3. Vigenere Cipher : {hasil_vigenere}\n")
                        f.write(f"4. Patriot Cipher  : {hasil_patriot}\n")
                        f.write(f"5. Playfair Cipher : {hasil_playfair}\n")
                        f.write(f"6. Caesar Cipher   : {hasil_caesar}\n")
                    else:
                        f.write(f"HASIL {operasi}:\n{hasil}\n")
                print(f"✓ Hasil disimpan ke {nama_file}")
            except Exception as e:
                print(f"❌ Error menyimpan file : {e}")


if __name__ == "__main__":
    main()
