def encrypt(text, shift):
    encrypted = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - start + shift) % 26 + start)
        else:
            encrypted += char

    return encrypted


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("=" * 40)
    print("Caesar Cipher Encryption Tool")
    print("=" * 40)

    message = input("Enter your message: ")
    shift = int(input("Enter shift value: "))

    encrypted = encrypt(message, shift)
    decrypted = decrypt(encrypted, shift)

    print("\nEncrypted Message:")
    print(encrypted)

    print("\nDecrypted Message:")
    print(decrypted)


if __name__ == "__main__":
    main()
