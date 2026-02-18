pessoa = {"nome": "Messias", "idade": 33,} 
pessoas = dict(nome="Messias", idade=33,) 
pessoas["telefone"] = "11999999999" 
print(pessoa)

dados = {"nome": "Messias", "sobrenome": "Silva", "idade": 33,}
print(dados["sobrenome"])
print(dados.get("sobrenome")) #
copias = dados.copy()
copias["sobrenome"] = "Santos"