#Desenvolva um programa que simule um caixa eletronico
# Iniciar com saldo de R$1000 e solicitar ao usuário o valor que deseja sacar
#Após a tentativa de saque, exibe a mensagens adequadas informando o resultado da operação
#e finalize o programa
#Utilize a estrutura de tratamento de erros.

print()
print('#### MENU DE SAQUE ####')
print(30*'-')


try:
    saldo_inicial = 1000
    print(f'Seu saldo inicial é de R${saldo_inicial}')
    saque = float(input('Insira o valor que quer sacar: '))
    saldo_final = saldo_inicial -  saque

    if saque < 20:
        print('Não pode sacar valor abaixo do mínimo disponível.')

    elif saque <= saldo_inicial:
        print(f'\nO valor de saque é R${saque}, assim você tem ainda na conta R${saldo_final} ')    

    else:
        saque > saldo_inicial
        print(f'Não pode sacar mais que o valor de saldo inicial = R${saldo_inicial}')

except (ValueError, TypeError):  
    print('\nErro - Informe os dados corretos. ') 

finally:    
    print('\nPrograma Finalizado')
    exit()