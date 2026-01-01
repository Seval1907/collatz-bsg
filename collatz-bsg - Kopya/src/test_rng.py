from cipher import encrypt

# Gerçek hayatta bilinmeyen seed
REAL_SEED = 42

# Saldırganın bildiği düz metin
KNOWN_PLAINTEXT = b"BSG_TEST"

# Önce gerçek ciphertext'i üretelim (kurban tarafı)
ciphertext = encrypt(REAL_SEED, KNOWN_PLAINTEXT)

print("Ciphertext:", ciphertext)
print("Bruteforce basliyor...\n")

# Saldırı: seed'i dene dene bul
for guess in range(0, 1000):
    trial = encrypt(guess, KNOWN_PLAINTEXT)
    if trial == ciphertext:
        print("SEED BULUNDU!")
        print("Bulunan seed:", guess)
        break
