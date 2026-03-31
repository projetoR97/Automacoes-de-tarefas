import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


# Ler a planilha
df = pd.read_excel('dados.xlsx')



driver = webdriver.Chrome()
driver.get('URL_DO_SEU_FORMULARIO')
time.sleep(2) 


# Loop para preencher o formulário
for index, linha in df.iterrows():
    # Localizar campos ( por ID, Name, XPath)
    campo_nome = driver.find_element(By.ID, '  ')
    campo_email = driver.find_element(By.NAME, 'email')
    botao_enviar = driver.find_element(By.XPATH, '/')


    # Preencher dados
    campo_nome.send_keys(str(linha['Nome']))
    campo_email.send_keys(str(linha['Email']))


    # Enviar e reiniciar (se necessário)
    botao_enviar.click()
    time.sleep(1)
    driver.refresh() 


driver.quit()




