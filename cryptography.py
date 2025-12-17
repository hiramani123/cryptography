from cryptography.fernet import Fernet
# Input message
message = input("Enter the string: ")
# Generate key
key = Fernet.generate_key()
fernet = Fernet(key)
# Encrypt message
encMessage = fernet.encrypt(message.encode())
print("\nOriginal string:", message)
print("Encrypted string:", encMessage)
# Ask user if they want to decrypt
choice = input("\n Do you want to decrypt the message ? (yes/no): ").strip().lower()
if choice == "yes":
    decMessage = fernet.decrypt(encMessage).decode()
    print("Decrypted string:", decMessage)
else:
    print("Alright! The message was not decrypted.")
