

from playwright.sync_api import sync_playwright
import pandas as pd


def extrair_dados():
    # Lista para armazenar os dados extraídos
    dados = []


    with sync_playwright() as p:
        # Abre o navegador (headless=False para ver o navegador abrindo)
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()
       
        # URL do site que deseja extrair
        page.goto("https://books.toscrape.com")


        # Encontrar os elementos desejados (ex: títulos de livros)
        # O locator é a maneira do Playwright achar elementos HTML
        livros = page.locator(".product_pod").all()


        for livro in livros:
            titulo = livro.locator("h3 a").get_attribute("title")
            preco = livro.locator(".price_color").inner_text()
           
            # Adiciona os dados em um dicionário
            dados.append({
                "Título": titulo,
                "Preço": preco
            })
           
        browser.close()


    # 3. Criar a Planilha com Pandas
    df = pd.DataFrame(dados)
   
    # Salvar em CSV (planilha)
    df.to_csv("livros.csv", index=False, encoding="utf-8-sig")
    print("Dados salvos com sucesso em livros.csv")


if __name__ == "__main__":
    extrair_dados()


