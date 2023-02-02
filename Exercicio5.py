#Geração de Dados Aleatórios e Filtragem Avançada
# Pergunta: Use o NumPy para gerar um array com 50 temperaturas diárias aleatórias entre 15ºC e 40ºC. Converta para Pandas, classifique cada dia como "Frio", "Agradável" ou "Calor" com base em condições lógicas e conte quantos dias caíram em cada categoria.

import numpy as np # Usado para gerar os números aleatórios
import pandas as pd # Usado para tabular os dados e aplicar a lógica de classificação

# 1. Gerar 50 temperaturas aleatórias inteiras entre 15 e 40 graus
# np.random.randint(limite_inferior, limite_superior, tamanho_do_array)
temperaturas_aleatorias = np.random.randint(15, 41, size=50)

# 2. Criar um DataFrame listando o dia (1 a 50) e a temperatura correspondente
df_clima = pd.DataFrame({
    'Dia': range(1, 51), # Gera números sequenciais de 1 a 50
    'Temperatura_C': temperaturas_aleatorias
})

# 3. Criar uma função para classificar o clima
def classificar_clima(temp):
    """Retorna uma string de categoria baseada no valor da temperatura."""
    if temp < 20:
        return 'Frio'
    elif 20 <= temp <= 30:
        return 'Agradável'
    else:
        return 'Calor'

# 4. Aplicar a função a toda a coluna de Temperatura usando o método .apply()
# Isso passa o valor de cada linha para a função 'classificar_clima' e salva o retorno em uma nova coluna
df_clima['Categoria'] = df_clima['Temperatura_C'].apply(classificar_clima)

print("--- Primeiros 10 dias registrados ---")
# .head(10) mostra apenas as 10 primeiras linhas para o console não ficar muito cheio
print(df_clima.head(10)) 

# 5. Contar quantos dias ocorreram para cada categoria
# value_counts() faz a contagem de ocorrências únicas de uma coluna
contagem_categorias = df_clima['Categoria'].value_counts()

print("\n--- Resumo Mensal do Clima ---")
print(contagem_categorias)