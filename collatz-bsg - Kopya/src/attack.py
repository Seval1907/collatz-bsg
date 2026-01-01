from cipher import encrypt

REAL_SEED = 42
KNOWN_PLAINTEXT = b"BSG_TEST"

ciphertext = encrypt(REAL_SEED, KNOWN_PLAINTEXT)

print("Ciphertext:", ciphertext)
print("Bruteforce basliyor...\n")

for guess in range(0, 1000):
    if encrypt(guess, KNOWN_PLAINTEXT) == ciphertext:
        print("SEED BULUNDU!")
        print("Bulunan seed:", guess)
        break
