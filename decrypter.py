from  cryptography.fernet import Fernet

chave = Fernet.generate_key()
fernet = Fernet(chave)

mensagem = b"Laboratorio DIO"
token = fernet.encrypt(mensagem)
original = fernet.decrypt(token)

print(original)
