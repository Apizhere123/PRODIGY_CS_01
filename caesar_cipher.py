# Caesar Cipher - Encryption & Decryption
# Part of Cybersecurity Internship at Prodigy Infotech

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # only shift letters
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result


def decrypt(cipher_text, shift):
    return encrypt(cipher_text, -shift)


if __name__ == "__main__":
    print("=== Caesar Cipher ===")
    choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().lower()
    text = input("Enter your message: ")
    shift = int(input("Enter shift key (number): "))

    if choice.startswith('e'):
        encrypted = encrypt(text, shift)
        print(f"\nEncrypted Text: {encrypted}")
    elif choice.startswith('d'):
        decrypted = decrypt(text, shift)
        print(f"\nDecrypted Text: {decrypted}")
    else:
        print("Invalid choice! Please select Encrypt or Decrypt.")
