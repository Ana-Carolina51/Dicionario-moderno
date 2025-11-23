meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "CAO": "E quando alguem diz mentira",
            "MDS": "Abreviação de ai meu deus",
            "BISCOITEIRO": "Pessoa que gsota de chamar atenção",
            "MEC": "Ficar tranquilo",
            }

print(meme_dict.keys())

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Palavra não encontrada")
