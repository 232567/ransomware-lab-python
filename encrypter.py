from cryptography.fernet import   Fernet


chave = Fernet.generate_key()
mensagem = b"Teste Dio"
print(mensagem)



fernet = Fernet(chave)
criptografada = fernet.encrypt(mensagem)
print(criptografada)

original = fernet.decrypt(criptografada)
print(original)

assert original == mensagem
print("Test aprovado")
