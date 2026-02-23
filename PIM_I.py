import json
import matplotlib.pyplot as plt
import os

tentativas = 0
opcao = 0
usuarios = []

# Tenta carregar os usuários já existentes no arquivo JSON
if os.path.exists("usuarios.json"):
    with open("usuarios.json", "r", encoding="utf-8") as f:
        try:
            usuarios = json.load(f)
        except json.JSONDecodeError:
            usuarios = []

while True:
    senha = input('Digite a senha de acesso: ')
    tentativas += 1
    
    if senha != 'ACESSOPIM':
        if tentativas < 3:
            print(f'Senha incorreta, você só tem mais {3 - tentativas} tentativa(s).')
        else:
            break
            
    elif senha == 'ACESSOPIM':
        print('\n===== Cadastro de usuários =====')
        while True:
            print('\n\tMENU')
            print('[ 1 ] Cadastrar novo usuário')
            print('[ 2 ] Listar usuários')
            print('[ 3 ] Sair do programa')
            print('[ 4 ] Mostrar status dos usuários')
            
            try:
                opcao = int(input('Sua opção: '))
            except ValueError:
                print('Por favor, digite um número válido.')
                continue

            if opcao == 3:
                break
                
            elif opcao == 1:
                nome = input('Nome: ').strip().title()
                try:
                    nota1 = float(input('Nota 1: '))
                    nota2 = float(input('Nota 2: '))
                except ValueError:
                    print('Nota inválida. Cadastro cancelado (digite apenas números).')
                    continue
                    
                media = (nota1 + nota2) / 2
                
                # Inserindo o usuário e a média de forma mais direta
                usuarios.append([nome, media])
                
                # Salvando no arquivo JSON
                with open("usuarios.json", "w", encoding="utf-8") as f:
                    json.dump(usuarios, f, indent=4, ensure_ascii=False)
                
                print(f'>>> Usuário "{nome}" cadastrado com sucesso!')
                
            elif opcao == 2:
                if len(usuarios) > 0:
                    for pos, c in enumerate(usuarios):
                        print(f'\t\033[1;33mUsuário {pos + 1}\033[0m')
                        if usuarios[pos][1] >= 6:
                            print(f'Nome: {usuarios[pos][0]}\nMédia: \033[32m{usuarios[pos][1]:.1f}\033[0m')
                        else:
                            print(f'Nome: {usuarios[pos][0]}\nMédia: \033[31m{usuarios[pos][1]:.1f}\033[0m')
                        print('-=' * 10)
                else:
                    print('>>> Nenhum usuário cadastrado.')
                    
            elif opcao == 4:
                if len(usuarios) > 0:
                    aprovados_atuais = sum(1 for u in usuarios if u[1] >= 6)
                    reprovados_atuais = sum(1 for u in usuarios if u[1] < 6)
                    
                    for pos, c in enumerate(usuarios):
                        print(f'\t\033[1;33mUsuário {pos + 1}\033[0m')
                        if usuarios[pos][1] >= 6:
                            print(f'Nome: {usuarios[pos][0]}\nMédia: {usuarios[pos][1]:.1f}\nStatus: Aprovado.')
                        else:
                            print(f'Nome: {usuarios[pos][0]}\nMédia: {usuarios[pos][1]:.1f}\nStatus: Reprovado.')
                        print('-=' * 10)
                    print(f'>>> Total de aprovados: {aprovados_atuais}')
                    print(f'>>> Total de reprovados: {reprovados_atuais}')
                else:
                    print('>>> Nenhum usuário cadastrado.')
                    
            else:
                print('>>> Opção inválida, tente novamente.')
                
        # Sai do loop principal de senha se o usuário já escolheu sair (opção 3)
        if opcao == 3:
            break

if opcao == 0:
    print(f'\nVocê errou a senha {tentativas} vezes. Acesso negado!')
else:
    print('\nPrograma encerrado.')

# Gera o gráfico apenas se houver usuários cadastrados
if len(usuarios) > 0:
    aprovados = sum(1 for u in usuarios if u[1] >= 6)
    reprovados = sum(1 for u in usuarios if u[1] < 6)

    status = ['Aprovados', 'Reprovados']
    quantidade = [aprovados, reprovados]

    plt.bar(status, quantidade, color=['green', 'red'])
    plt.title('Situação dos Alunos')
    plt.ylabel('Quantidade')
    plt.xlabel('Status')
    
    # Faz com que o eixo Y mostre apenas números inteiros
    plt.yticks(range(max(quantidade) + 2))
    
    plt.tight_layout()
    plt.show()
else:
    print("Não há usuários registrados para gerar o gráfico.")