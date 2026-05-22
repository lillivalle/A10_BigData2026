def calcula_multa(x): # funcoes sempre no topo
    quantidade_multa = x - 100
    valor_multa = quantidade_multa * 4
    return quantidade_multa, valor_multa

print(30*'-')
print('''
#### PESO DA PESCADA ####
      ''')
print(30*'-')
try:
    peso = float(input("\nDigite a quantidade em quilos(kg): "))

    if peso > 100:
        quantidade_multa, valor_multa = calcula_multa(peso)
        print(f"\nA quantidade pescada ultapassou o limite com {quantidade_multa} kg excedentes!")
        print(f"Uma multa de R${valor_multa:.2f} será aplicada.")

    elif peso <= 0:
         print('A cálculo de limite de pescada não consegue ser calculado com peso de 0 kg.')

    else:
        print(f"\nA quantidade pescada foi de {peso} kg, sem ultrapassar o limite de peso.")

except (ValueError, TypeError):
        print('\nErro - Informe os dados corretos.')

except (KeyboardInterrupt):
        print('\nPrograma encerrado pelo usuário')

finally:
     print('\nPrograma Finalizado')
     exit()    
