import pandas as pd
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
import time
import re


print("Script Iniciado") #-> Log Console

#region Parametros
URL = 'https://www.cepdobrasil.com.br/'
Arquivo_csv = 'Ceps.csv'
#endregion

#region Config Browser
options = Options()
options.add_experimental_option('excludeSwitches', ['enable-logging']) #-> removendo Warning da console
driver = webdriver.Chrome() #->Drive chrome Selenium
wait = WebDriverWait(driver,10)#-> Aguardando pagina dinamicamente
#endregion

CEPS = pd.read_csv(Arquivo_csv,sep=";") #-> Carregando CSV

#region Abrindo Navegador
driver.get(URL)
driver.maximize_window()
#endregion

for index in range(len(CEPS)):

    #region Pesquisa CEP
    driver.find_element('xpath','//*[@id="cep"]').send_keys(f"{CEPS.loc[index,'CEP']:08}") #-> Inserindo CEP
    driver.find_element('xpath','//*[@id="btn1"]').click() #-> Pesquisando
    wait
    #endregion
    try:
        Rua = driver.find_element('xpath','/html/body/section/div/article/div[2]/div[2]/div[1]/div/div[2]/a[1]/span[2]').text # -> Busca a rua
        Bairro = driver.find_element('xpath','/html/body/section/div/article/div[2]/div[2]/div[1]/div/div[2]/a[2]').text # -> Busca o bairro
        Bairro = re.sub('BAIRRO:\s+','',Bairro)# -> Remove "Bairro: "
        UF = driver.find_element('xpath','/html/body/section/div/article/div[2]/div[2]/div[1]/div/div[2]/span[5]').text# -> Busca o UF
        print(f"Cep:{CEPS.loc[index,'CEP']:08} Encontrado")#-> Log Console
    except:
        Rua = Bairro = UF = "CEP invalido" #-> Caso não encontre o CEP informado   
        print(f"O CEP: {CEPS.loc[index,'CEP']:08} não foi encontrado")#-> Log Console

    driver.get(URL)

    #region Preenchendo CSV 
    CEPS.loc[index,'Rua'] = Rua
    CEPS.loc[index,'Bairro'] = Bairro
    CEPS.loc[index,'UF'] = UF
    #endregion


CEPS.to_csv('Resultado_CEP_case1.csv',index=False,sep=";",encoding='utf-8-sig')#-> Gravando os dados em CSV
print("Csv Gerado")# -> Log Finalização



