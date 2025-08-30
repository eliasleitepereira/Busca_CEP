import pandas as pd
import requests

print("Script Iniciado")#-> Log Console

#region Parametros
URL = rf"https://cep.awesomeapi.com.br/json/"
Arquivo_csv = 'Ceps.csv'
#endregion

#region Lendo e configurando o CSV
CEPS = pd.read_csv(Arquivo_csv,sep=";") #-> Carregando CSV
CEPS['Lat'] ='' #-> Adicionando coluna
CEPS['Lng'] ='' #-> Adicionando coluna
#endregion

for index in range(len(CEPS)):
    try:
        # Fazendo a requisição do CEP
        Retorno = requests.get(f"{URL}{CEPS.loc[index,'CEP']:08}")

        # Verificando se a requisição foi bem-sucedida (status code 200)
        if  Retorno.status_code == 200:
            print(f"Code Status: {Retorno.status_code}| CEP:{CEPS.loc[index,'CEP']:08} ") #-> Log Console
            # Convertendo a resposta para JSON
            dados = Retorno.json()
            
            #Preenchendo CSV
            CEPS.loc[index,'Rua'] = dados["address"]
            CEPS.loc[index,'Bairro'] = dados["district"]
            CEPS.loc[index,'UF'] = dados["state"]
            CEPS.loc[index,'Lat'] = dados["lat"]
            CEPS.loc[index,'Lng'] = dados["lng"]

        # Retorno de CEP invalido
        elif Retorno.status_code == 400:
            print(f"Code Status: {Retorno.status_code}| CEP: {CEPS.loc[index,'CEP']:08}")#-> Log Console
            CEPS.loc[index,['Rua','Bairro','UF','Lat','Lng']] = "CEP invalido" #Preenchendo CSV com aviso

        #Retorno de CEP nao encontrado
        elif Retorno.status_code == 404:
            print(f"Code Status: {Retorno.status_code}| CEP:{CEPS.loc[index,'CEP']:08}")#-> Log Console
            CEPS.loc[index,['Rua','Bairro','UF','Lat','Lng']] = "CEP não encontrado" #Preenchendo CSV com aviso

    #Caso ocorra algum erro não esperado
    except Exception as erro:
        print(erro)

CEPS.to_csv('Resultado_CEP_case2.csv',index=False,sep=";",encoding='utf-8-sig') #-> Gravando os dados em CSV
print("Csv Gerado")# -> Log Finalização

