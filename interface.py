import time
from complemento import(
    colorir,
    clear,
    opcoes
)
from core import(
    criar,
    excluir,
    renomear,
    mover,
    ler,
    pesquisar_ex,
    pesquisar_ar,
    ver_palavras,
    escrever,
    escrever_log
)


def ascii():
    print(colorir(R""" ███▄ ▄███▓ ▄▄▄       ███▄    █  ██▓ ██▓███   █    ██  ██▓    ▄▄▄     ▄▄▄█████▓▓█████ 
▓██▒▀█▀ ██▒▒████▄     ██ ▀█   █ ▓██▒▓██░  ██▒ ██  ▓██▒▓██▒   ▒████▄   ▓  ██▒ ▓▒▓█   ▀ 
▓██    ▓██░▒██  ▀█▄  ▓██  ▀█ ██▒▒██▒▓██░ ██▓▒▓██  ▒██░▒██░   ▒██  ▀█▄ ▒ ▓██░ ▒░▒███   
▒██    ▒██ ░██▄▄▄▄██ ▓██▒  ▐▌██▒░██░▒██▄█▓▒ ▒▓▓█  ░██░▒██░   ░██▄▄▄▄██░ ▓██▓ ░ ▒▓█  ▄ 
▒██▒   ░██▒ ▓█   ▓██▒▒██░   ▓██░░██░▒██▒ ░  ░▒▒█████▓ ░██████▒▓█   ▓██▒ ▒██▒ ░ ░▒████▒
░ ▒░   ░  ░ ▒▒   ▓▒█░░ ▒░   ▒ ▒ ░▓  ▒▓▒░ ░  ░░▒▓▒ ▒ ▒ ░ ▒░▓  ░▒▒   ▓▒█░ ▒ ░░   ░░ ▒░ ░
░  ░      ░  ▒   ▒▒ ░░ ░░   ░ ▒░ ▒ ░░▒ ░     ░░▒░ ░ ░ ░ ░ ▒  ░ ▒   ▒▒ ░   ░     ░ ░  ░
░      ░     ░   ▒      ░   ░ ░  ▒ ░░░        ░░░ ░ ░   ░ ░    ░   ▒    ░         ░   
       ░         ░  ░         ░  ░              ░         ░  ░     ░  ░           ░  ░
                                                                                      """, "verde"))
    print("\n")

def redirecionar(escolha):
    escrever_log("aviso", "funçao (interface.py/redirecionar) ativada")
    clear()
    match escolha:
        case "1":
            print(colorir("voce escolheu criar um arquivo/diretorio", "verde"))
            print(colorir("voce vai criar um arquivo?", "verde"))
            print(colorir("(se voce quiser voltar digite 0)", "vermelho"))
            res = input(colorir("[S/N]: ", "verde")).strip().upper()
            if res == "S":
                print(colorir("digite o nome do seu arquivo(com extensao) logo abaixo:", "verde"))
                n = input(colorir(">>> ", "verde")).strip()
                if not n:
                    print(colorir("É preciso digitar alguma coisa ", "vermelho"))
                criar(n)
            elif res == "N":
                print(colorir("digite o nome do seu diretorio logo abaixo:", "verde"))
                print(colorir("Nao é oque vc queria? digite 0 pra voltar pro painel", "vermelho"))
                n = input(colorir(">>> ", "verde")).strip()
                if n.lower() == "0":
                    print(colorir("ok", "verde"))
                    time.sleep(3)
                    return
                else:
                    criar(n, tipo="dir")
            elif res == "0":
                escrever_log("abortado", "Usuario retornou ao painel")
                print(colorir('OK', "verde"))
                time.sleep(1)
                return
            else:
                print(colorir("ESCOLHA NAO ENCONTRADA", "vermelho"))
                escrever_log("erro", "decisao nao encontrada")
                time.sleep(3)
                return
        case "2":
            print(colorir("digite o nome do diretorio na qual voce deseja excluir", "verde"))
            print(colorir("Se quiser voltar para o painel digite 0", "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir('OK', "verde"))
                escrever_log("abortado", "usuario voltou ao painel")
                return
            excluir(n)
        case "3":
            print(colorir("digite o nome do arquivo no qual voce quer renomear", "verde"))
            print(colorir('quer voltar para o painel? digite 0', "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou ao painel")
                return
            clear()
            print(colorir("agora digite o seu novo nome", "verde"))
            nv = input(colorir(">>>","verde")).strip()
            renomear(n,nv)
        case "4":
            print(colorir("digite o nome do arquivo no qual voce quer mover", "verde"))
            print(colorir("quer voltar para o painel? digite 0", "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou para o painel")
                return
            clear()
            print(colorir("agora digite o seu destino", "verde"))
            d = input(colorir(">>>", "verde"))
            mover(n,d)
        case "5":
            print(colorir("digite o nome do arquivo no qual voce quer ver o conteudo", "verde"))
            print(colorir("Quer voltar para o painel? digite 0", "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou para o painel")
                return
            ler(n)
        case "6":
            print(colorir("digite a extensao", "verde"))
            print(colorir("Quer voltar para o painel? digite 0", "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou para o painel")
                return
            pesquisar_ex(n)
        case "7":
            print(colorir("deseja procurar arquivo somente pelo nome?(sem extensao)", "amarelo"))
            print(colorir("Quer voltar para o painel? digite 0", "vermelho"))
            s = input(colorir("[S/N]: ", "verde")).strip().upper()
            if s == "S":
                clear()
                print(colorir("digite o nome do arquivo requisitado","verde"))
                n = input(colorir(">>>", "verde"))
                pesquisar_ar(n)
            elif s == "N":
                clear()
                print(colorir("digite o nome(com extensao) do arquivo requisitado", "verde"))
                n = input(colorir(">>>", "verde")).strip()
                pesquisar_ar(n, sem_extensao=False)
            elif s == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou ao painel")
                return
            else:
                print(colorir("Opçao nao encontrada", "vermelho"))
                escrever_log("erro", "opçao nao encontrada")
                time.sleep(2)
                return
        case "8":
            print(colorir('digite a palavra requisitada', "verde"))
            print(colorir("Quer voltar pro painel? digite 0", "vermelho"))
            n = input(colorir(">>>", "verde")).strip()
            if n == "0":
                print(colorir('OK', 'verde' ))
                escrever_log("abortado", "usuario voltou ao painel")
                return
            ver_palavras(n)
        case "9":
            print(colorir('Digite o nome do arquivo(com extensao) no qual voce quer escrever alguma coisa', 'verde'))
            print(colorir("Digite 0 se quiser voltar pro painel", "vermelho"))
            n = input(colorir(">>> ", "verde")).strip()
            if n == "0":
                print(colorir("OK", "verde"))
                escrever_log("abortado", "usuario voltou ao painel")
                return
            clear()
            print(colorir("Agora digite oque voce vai escrever no arquivo", "verde"))
            nv = input(colorir(">", "verde"))
            escrever(n, nv)
            
        case _:
            print(colorir("Escolha nao reconhecida!!!", "vermelho"))
            escrever_log("erro", "Escolha nao reconhecida")
            time.sleep(3)
            return

def painel():
    escrever_log("aviso", "funçao (interface.py/painel) ativada")
    while True:
        clear()
        ascii()
        for escolha, acao in opcoes.items():
            print(colorir(F"[{escolha}]: ({acao})", "verde"))
        print(colorir("\nQual é a sua decisao?", "verde"))
        dec = input(colorir(">>> ", "verde")).upper().strip()
        escrever_log("aviso", F"Usuario escolheu a opçao {dec}")
        if dec == "EX":
            print(colorir("SAINDO!!!\n", "verde"))
            escrever_log("ok", "sessao encerrada")
            time.sleep(1)
            break
        redirecionar(dec)
    clear()

if __name__ == "__main__":
    print("esse codigo ficou horrivel")