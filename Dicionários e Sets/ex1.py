#Crie um dicionário vendas que armazena o número de vendas por vendedor. As chaves são os nomes e os valores são as vendas (ex: {"Ana": 10, "Bruno": 15, "Carla": 8}). Adicione um novo vendedor, "Pedro", com 12 vendas. Depois, remova a vendedora "Carla" do dicionário. Por fim, calcule e imprima a soma total de todas as vendas restantes.

vv = {"Ana": 10, "Bruno": 15, "Carla": 8}

vv ["Pedro"] = 12

print(vv)

vv.pop("Carla")

print(vv)