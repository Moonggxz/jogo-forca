from random import shuffle

def sortear_palavras():
    palavras = []

    with open('palavras.txt', 'r', encoding='utf-8') as f:
        for linha in f:
            palavras = linha.strip().split(',')

        shuffle(palavras)

        return palavras[0]


letra:str = ''
erros:int = 0
vitorias:int = 0
derrotas:int = 0
palavra:str = sortear_palavras()
palavra_escondida:list = ['_' for _ in palavra]
letras_incorretas:list = []
letras_validas:list = [chr(i) for i in range(97,122 + 1)]
tentativas:int = 6
verificar:str = ''
tmn:int = len(palavra_escondida) * 5

while True:
    print('='* tmn )
    print(f'{"\033[1mJogo da forca\033[m":-^{tmn + 7}}')
    print('='* tmn )
    if vitorias > 0 or derrotas > 0:
        print(f'\033[1mVocê tem\033[m : \033[1;33m{vitorias}\033[m Vítorias & \033[1;31m{derrotas}\033[m Derrotas')
    print('=' * tmn)
    print(f'\033[1;31mVocê tem {tentativas - erros} tentativas\033[m\nTente adivinhar a palavra:')
    print(f'''{'\033[1;34m=\033[m'*tmn}
    +-------+
            |
    |       |
    {'◯' if erros > 0 else '':<1}       |
   {'/|\\'[0:erros - 1] if erros > 1 else '':<3}      |
   {'/' if erros > 4 else '':<1} {'\\' if erros > 5 else '':<1}      |
            |    
{'\033[1;32m=\033[m'*tmn}''')

    print('\033[1;31m-\033[m' * tmn)
    print(f'\033[1;31mLetras Erradas: \033[m')
    for n in letras_incorretas:
        print(f'{n}',end=' ')
    print('\n' + ('\033[1;31m-\033[m' * tmn))
    print('=' * tmn)
    print(palavra_escondida)
    print('=' * tmn)
    while True:

        try:
            letra = str(input('Digite uma letra: ')).strip().replace(' ','').lower()[0]

            while letra not in letras_validas:
                print(f'\033[1;31mEssa letra não é valída tente outra!\033[m')
                letra = str(input('Digite uma letra: ')).strip().replace(' ','').lower()[0]

        except IndexError:
            print(f'\033[1;31mDigite uma letra correta! \033[m')
            continue

        except KeyboardInterrupt:
            exit(f'\n\033[1;31mO usuario quis sair do programa\033[m')

        else:
            break

    print('\n' * 22)

    if letra in palavra_escondida:
        print(f'\033[1;31mNão pode repetir a letra :<\033[m')
        erros += 1

    if letra in palavra:
        indices = [i for i, c in enumerate(palavra) if c == letra]

        for i,v in enumerate(palavra_escondida):

            if i in indices:
                palavra_escondida[i] = letra

    else:

        erros += 1

        if letra not in letras_incorretas:

            letras_incorretas.append(letra)



    if erros >= tentativas:
        derrotas += 1

        print(f'\033[1;31mVocê perdeu!\033[m\nA palavra era {palavra}')
        print('-'*tmn)
        print(f' {'◯'}\n{'/|\\'}\n{'/'} {'\\'}')
        print('_'*tmn)

    for n in palavra_escondida:
        verificar += n

    if verificar == palavra:
        vitorias += 1
        print(f'\033[1;32mVocê venceu o jogo!!! a palavra era {palavra}\033[m')

    else:
        verificar = ''

    if verificar == palavra or erros >= tentativas:
        op = str(input('Quer continuar o jogo? [s/n] :')).strip().lower().replace(' ', '')[0]
        if op == 's':
            palavra = sortear_palavras()
            palavra_escondida = ['_' for _ in palavra]
            letras_incorretas = []
            tmn = len(palavra_escondida) * 5
            erros = 0
            continue

        elif op == 'n':
            break

        else:
            exit('\033[1;31mVocẽ não escolheu nenhuma opção\033[m')

print(f'Fim do jogo! Obrigada por jogar feito pelo \033[1;32m1º Informatica :>\033[m')