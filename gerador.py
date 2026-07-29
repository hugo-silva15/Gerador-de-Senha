import random

text = ["user_hugo", "user_felipe", "user_gustavo"]
num = [1, 2, 3 ,4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
esp = ["$", "?", "@", "%", "#", "&", "!", "*", "¨", "||", "_", "-", "+", "=", "/", "^", ":", ";"]
senha = ""

print("="*40)
print("\n GERADOR DE SENHA")

for i in range(1):
    senha += random.choice(text)
    senha += str(random.choice(num))
    senha += "".join(random.sample(esp, 5))

print("\n Senha gerada: ", senha, "\n")
print("="*40)