import requests

id = 22

url = f"https://67efe7452a80b06b8896368d.mockapi.io/camisa/{id}"

response = requests.delete(url)

if response.status_code == 200:
    delete_post = response.json()
    print(f"Id {id} deletado com sucesso!")
    print(delete_post)

else:
    print(f"Falha na requisição: {response.status_code} {response.text}")

