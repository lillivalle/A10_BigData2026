import os

os.system('cls')
print('\nMédia Por Funcionários')
print(30*'-')

try: #tente executar
    # bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos Vendedores: '))


    media_por_vendedores = total_produzido / vendedores
    print(f'Média produzida: {media_por_vendedores}')

#Exceções Múltiplas (deu erro vai para um dos dois abaixo)
except Exception as e: #aconteceu um tipo de erro, tem a ver com exceção?
    print(f'\nErro Inesperado! {e}')
#except (ValueError, TypeError):  
#    print('\nErro - Informe os dados corretos. ')    

#except ZeroDivisionError: #se o número é dividido por zero
#    print('\nErro - Verificador não pode ser zero')

#except KeyboardInterrupt:
#        print('\nPrograma encerrado pelo usuário')
#exit()
# ou o 'break' para encerrar

else: # executou e não deu erro vai pro else
    print('\nDentro do Else:')
    print(f'Média Produzida: {media_por_vendedores}')

finally: 
    print('Programa Finalizado! ')
# ----------------------------------------------------------------

# Exceção genérica, quando tu não sabe qual é o erro
