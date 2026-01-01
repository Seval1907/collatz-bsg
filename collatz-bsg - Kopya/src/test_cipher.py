from cipher import encrypt, decrypt

seed = 42
plaintext = b"BSG_TEST"

ciphertext = encrypt(seed, plaintext)
print("Cipher:", ciphertext)

recovered = decrypt(seed, ciphertext)
print("Recovered:", recovered)
