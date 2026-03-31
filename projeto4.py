import requests
from bs4 import BeautifulSoup
import pandas as pd


# 1. Obter o conteúdo da página
url = 'http://books.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')


# 2. Raspagem e Estruturação dos Dados
# Encontrar todos os livros na página
livros = soup.find_all('article', class_='product_pod')


lista_dados = []


for livro in livros:
    # Extrair título e preço
    titulo = livro.h3.a['title']
    preco = livro.find('p', class_='price_color').text
    
    # Adicionar a uma lista de dicionários
    lista_dados.append({
        'Título': titulo,
        'Preço': preco
    })


# 3. Criar DataFrame do Pandas
df = pd.DataFrame(lista_dados)


# 4. Salvar em CSV
# index=False remove a coluna de índices numéricos (0, 1, 2...)
# encoding='utf-8' garante que caracteres especiais funcionem
df.to_csv('livro4.csv', index=False, encoding='utf-8')


print("Dados salvos com sucesso em livro4.csv!")

