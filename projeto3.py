from playwright.sync_api import sync_playwright
with sync_playwright() as p:
   browser = p.chromium.launch(headless=False)
   page = browser.new_page()
   page.goto("https://www.olx.com.br/anuncios/livros-10-reais")
   print(page.title())
   page.get_by_role("link", name="Qualquer Livro: 10 reais!").inner_text()
   print(f"Texto : {page}")
   browser.close()
