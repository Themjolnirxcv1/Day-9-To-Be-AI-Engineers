# 1. Konsep Dasar If

# If itu pengambil keputusan.
# Program ngecek kondisi → hasilnya True / False.

# Operator Perbandingan
    # ==  sama dengan
    # !=  tidak sama dengan
    # <   lebih kecil
    # <=  lebih kecil atau sama
    # >   lebih besar
    # >=  lebih besar atau sama


# 2. If Statement (Dasar)
a = 33
b = 200

# Mengecek apakah b lebih besar dari a
if b > a:
    print("b lebih besar dari a")


# 🧠 Cara mikir Python:
    # Cek kondisi b > a
        # Kalau True → jalanin blok
        # Kalau False → dilewatin


# 3. Indentation (INI WAJIB PAHAM)
# Python bukan pakai kurung, tapi spasi.

# BENAR
if a < b:
    print("Ini jalan")

# SALAH (error)
if a < b:
print("Ini error")

# 📌 Semua baris dalam satu blok harus sejajar.



# 4. Multiple Statement dalam If
age = 20

if age >= 18:
    print("Dewasa")
    print("Boleh milih")
    print("Tanggung jawab penuh")

# 📌 Selama indentasinya sama, semua dianggap satu blok.



# 5. Boolean di If (Clean Code)
is_logged_in = True

# Boolean bisa langsung dipakai
if is_logged_in:
    print("Welcome back")

# Nilai yang dianggap False:
    # 0
    # ""
    # None
    # [], {}, ()
    # Selain itu → True. Bahkan "False" itu True.

# 6. Elif (Cabang Keputusan)
# Dipakai kalau pilih satu dari banyak kondisi.

score = 75

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
else:
    print("Tidak lulus")

# 📌 Python cek dari atas ke bawah
# 📌 Ketemu True → berhenti



# 7. Else (Fallback)
# Else = jalan terakhir kalau semua gagal.

number = 7

if number % 2 == 0:
    print("Genap")
else:
    print("Ganjil")

# 📌 Else HARUS PALING AKHIR
# 📌 Ga boleh ada elif setelah else



# 8. Shorthand If (One-liner)

# a. If satu baris
if a > b: print("a lebih besar")

# b. If–Else satu baris (Ternary)
print("A") if a > b else print("B")

# c. Assign value pakai ternary (SERING DIPAKAI)
a = 10
b = 20

# Menentukan nilai terbesar
bigger = a if a > b else b
print(bigger)


# 📌 Pola:
     # variable = value_if_true if condition else value_if_false


# 9. Logical Operators = Menggabung Kondisi


# and
if a > b and c > a:
    print("Dua-duanya benar")

# or
if a > b or a > c:
    print("Minimal satu benar")

# not
if not a > b:
    print("a tidak lebih besar dari b")


# 📌 Urutan eksekusi:
    # not
    # and
    # or



# 10. Nested If (If di dalam If)
# Dipakai kalau alur keputusan bertahap.

age = 25
has_license = True

if age >= 18:
    if has_license:
        print("Boleh nyetir")
    else:
        print("Perlu SIM")
else:
    print("Masih bocil")

# 📌 Kalau bisa disederhanakan pakai and, pakai and.
# 📌 Nested dipakai kalau logikanya bercabang kompleks.



# 11. Pass Statement (Placeholder)
age = 16

if age < 18:
    pass  # nanti diisi logikanya
else:
    print("Akses diterima")


# 📌 pass = “gue tau ini kosong, tenang”
# 📌 Dipakai saat:
    # Bikin kerangka
    # Coding bertahap
    # Fungsi belum jadi



# RINGKASAN 
    # If = pengambil keputusan program
    # Elif = cabang alternatif
    # Else = fallback terakhir
    # Indentation = nyawa Python
    # Logical operator = penggabung logika
    # Ternary = versi ringkas if-else
    # Nested if = logika bertingkat
    # pass = placeholder aman