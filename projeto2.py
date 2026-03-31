

from selenium import webdriver
from selenium.webdriver.firefox.service import Service

from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
import pandas as pd
import time


# --- CONFIGURAÇÃO DO SELENIUM ---
options = Options()
# options.add_argument('--headless') # Roda sem abrir o navegador (opcional)
driver = webdriver.Firefox()


# Lista para armazenar os dados
dados_produtos = []


try:
    # --- ACESSAR O SITE ---
    url = "https://books.toscrape.com" # Site exemplo de livros
    driver.get(url)
    time.sleep(2) # Espera carregar


    # --- EXTRAÇÃO DE DADOS ---
    # Encontra todos os livros na página
    produtos = driver.find_elements(By.CLASS_NAME, "product_pod")


    for produto in produtos:
        # Pega o título (atributo 'title' do link)
        titulo = produto.find_element(By.TAG_NAME, "h3").find_element(By.TAG_NAME, "a").get_attribute("title")
        # Pega o preço (classe 'price_color')
        preco = produto.find_element(By.CLASS_NAME, "price_color").text
       
        # Adiciona na lista
        dados_produtos.append({
            "Título": titulo,
            "Preço": preco
        })


finally:
    # --- FECHAR O NAVEGADOR ---
    driver.quit()


# --- CRIAR PLANILHA COM PANDAS ---
df = pd.DataFrame(dados_produtos)
print(df) # Mostra no terminal


# Salvar em Excel
df.to_excel("livros2.xlsx", index=False)
print("Planilha salva com sucesso!")

