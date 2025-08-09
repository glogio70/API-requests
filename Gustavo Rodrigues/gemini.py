#invocar uma LLM(gemini) para responder perguntas diversas!
from google import genai
from google.genai import types #módulo de configurações/parâmetros para solicitações

# import dotenv
# dotenv.load_dotenv()

# Cria uma variável de ambiente para guardar a API
GEMINI_API_KEY = "AIzaSyCsLGjs.........4"
MODELO = "gemini-2.5-flash-lite" #modelo mais ecônimico e rápido do google

cliente = genai.Client(api_key=GEMINI_API_KEY)
#SE estiver usando dotenv, não é necessário inserir a chave manualmente

# resposta = cliente.models.generate_content(contents="Faça um HAIKU sobre um gato chamado Tibúrcio", model=MODELO)

# print(resposta.text)
# print(resposta.usage_metadata.total_token_count)

# resposta2 = cliente.models.generate_content(model=MODELO, contents="Conte alguns fayos sobre gatos", config=types.GenerateContentConfig(
#     system_instruction="Cada linha das suas respostas precisa conter um emoji!", temperature=2
# ))

# print(resposta2.text)
# print(resposta2.usage_metadata.total_token_count) #tokens utilizados


#mini desafio #1 - Fatos sobre comida
#print("Bem-vindo ao Fatos com garfo, pergunte qualquer coisa sobre comida!")
# pergunta = input("Eu quero saber sobre... ")
# resposta3 = cliente.models.generate_content(model="gemini-2.5-pro",config=types.GenerateContentConfig(system_instruction="Você é um especialista em nutrição e precisa responder todas as solicitações como se estivesse respondendo um tweet"), contents=pergunta )

# print(resposta3.text)
# print(resposta3.usage_metadata.total_token_count)

# ======== Respostas ESTRUTURADAS(json) ============
prompt = "Você é um especialista em astronomia e precisa responder fatos e características sobre planetas, sua resposta precisa sair no formato de um JSON, se você não souber alguma informação preencha a chave com ..."

resposta_json = cliente.models.generate_content(model="gemini-2.5-flash", contents="Planeta Terra", config=types.GenerateContentConfig(system_instruction=prompt))

print(resposta_json.text)
