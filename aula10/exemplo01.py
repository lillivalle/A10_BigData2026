import os

os.system('cls')
print('\nMédia Por Funcionários')
print(30*'-')

try:

    # bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos Vendedores: '))


    media_por_vendedores = total_produzido / vendedores
    print(f'Média produzida: {media_por_vendedores}')
except ValueError:  
    print('\nErro - Informe apenas números. ')

except ZeroDivisionError: #se o número é dividido por zero
    print('\nErro - Verificador não pode ser zero')

# ---------------------------------------------------------------------
    
    for i in range(3):
        print('\nMédia Por Funcionários')
        print(30*'-')

        try:

            #bloco de instruções
                total_produzido = float(input('Informe o total das vendas: '))
                vendedores = float(input('Quantos Vendedores: '))


                media_por_vendedores = total_produzido / vendedores
                print(f'Média produzida: {media_por_vendedores}')
                
        except ValueError:  
                print('\nErro - Informe apenas números. ')

        except ZeroDivisionError: #se o número é dividido por zero  
                print('\nErro - Verificador não pode ser zero. ')

        except KeyboardInterrupt:
                print('\nPrograma encerrado pelo usuário')