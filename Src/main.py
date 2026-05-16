import pandas 
#pandas transforma o csv em um dataframe, que é uma estrutura de dados tabular, 
# semelhante a uma planilha

data_frame = pandas.read_csv("Data/Bruto/Bruto.csv")

#Mostra as Primeiras linha do DataFrame
print(data_frame.head())

#Isso é MUITO importante no ETL
#Porque antes de transformar os dados, você precisa conhecer eles.
#.info() mostra as informações do dataframe quantas linhas, colunas, tipos de dados, etc
print(data_frame.info())

#isnull() quais valores estao vazios, sum() soma a quantidade de valores vazios por coluna
print(data_frame.isnull().sum())

def classificar_vicio(horas):
    if horas < 6:
        return "Mild"
    elif horas <= 7:
        return "Moderate"
    else:
        return "Severe"

#Dentro do primeiro colchete, cria uma verificação retornando um boleano,
#Fora dos colchetes, faz um filtro, retornando somente as linhas onde a verificação é verdadeira
#No final isso é: mostre apenas as linhas onde addiction_level está vazio
print(data_frame[data_frame["addiction_level"].isnull()][["addiction_level", "daily_screen_time_hours"]])

#Cria uma mascara, que é uma série de valores booleanos, onde cada valor indica se a 
# condição é verdadeira se a linha tem um valor nulo em addiction_level 
# ou falsa se a linha não tem um valor nulo em addiction_level
mascara = data_frame["addiction_level"].isnull()

#.loc() serve para localizar e modificar os dados do dataframe
#o que faz: “nas linhas vazias(de valor nulo) da coluna addiction_level,
#coloque Mild”
#dentro dos parenteses: Pega as horas de uso das linhas vazias. O apply() pega:cada valor passa na função devolve o resultado
data_frame.loc[mascara, "addiction_level"] = (
    data_frame.loc[mascara, "daily_screen_time_hours"]
    .apply(classificar_vicio)
    )

print(data_frame["addiction_level"].isnull().sum())