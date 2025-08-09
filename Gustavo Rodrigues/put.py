import requests

id = 6

url = f"https://67efe7452a80b06b8896368d.mockapi.io/camisa/{id}"

data = {
    "nome": "GustavoR",
    "marca": "Adidas",
    "preco": 49.00,
    "tamanho" : "M"
}

response = requests.put(url, json=data)

if response.status_code == 200:
    atualizado = response.json()
    print(f"Id {id} atualizado com sucesso!")
    print(atualizado)

else:
    print(f"Falha na requisição: {response.status_code} {response.text}")


