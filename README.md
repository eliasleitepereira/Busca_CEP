# Busca_CEP
Realiza a Busca por CEP, via selenium e API

CSV:
Composto pelas colunas:
- CEP -> Preenchido com os CEPS;
- Rua -> Coluna vazia;
- Bairro -> Coluna vazia;
- UF -> Coluna vazia;

Case1:
Bibliotecas utilizadas: Pandas | Selenium | Re
Responsavel por realizar a raspagem no site https://www.cepdobrasil.com.br/ dos CEPs que estão no CSV, obtendo:
- Rua;
- Bairro;
- UF;
Após essa raspagem, gera um csv com os dados obtidos nomeado de "Resultado_CEP_case1.csv"

Case2:
Bibliotecas utilizadas: Pandas | Resquests
Responsavel pela extração de dados via AP, obetendo:
- Rua;
- Bairro;
- UF;
- Latitude;
- Longitude;
Após a consulta, gera um csv com os dados obtidos nomeado de "Resultado_CEP_case2.csv"


