import shutil
import time
import re
from pathlib import Path
from complemento import(
    colorir,
    clear,
    escrever_log,
    erro
)


def criar(nome, tipo="arq"):
    escrever_log("aviso", "funçao (core.py/criar) ativada")
    try:
        if tipo == "arq":
            arquivo = Path(nome)
            arquivo.touch(exist_ok=True)
            print(colorir("CRIADO!!!", "verde"))
            escrever_log("sucesso", f"Arquivo {nome} criado com exito")
            time.sleep(3)
        elif tipo == "dir":
            diretorio = Path(nome)
            diretorio.mkdir(exist_ok=True)
            print(colorir("CRIADO!!!", "verde"))
            escrever_log('sucesso', F"Diretorio {nome} criado com exito")
            time.sleep(3)
        else:
            escrever_log("erro", "o programador é burro")
            raise TypeError("tipo nao encontrado")
    except PermissionError:
        clear()
        erro()
        escrever_log("erro", "erro de permissao")
        time.sleep(3)
    except FileNotFoundError:
        clear()
        erro()
        escrever_log("erro", "FileNotFoundError")
        time.sleep(3)
    except FileExistsError:
        clear()
        erro()
        escrever_log("erro", "FileExistsError")
        time.sleep(3)
    except NotADirectoryError:
        clear()
        erro()
        escrever_log("erro", "NotADirectoryError")
        time.sleep(3) 
    except TypeError:
        clear()
        erro()
        escrever_log("erro", "TypeError")
        time.sleep(3)
    except OSError:
        clear()
        erro()
        escrever_log("erro", "OSError")
        time.sleep(3)

def excluir(arquivo):
    escrever_log("aviso","funçao (core.py/excluir) ativada")
    clear()
    print(colorir(F"Deseja excluir o diretorio {arquivo}?", "amarelo"))
    print(colorir("(Se deseja voltar digite 0)", "vermelho"))
    resposta = input(colorir("[S/N]: ", "verde")).upper().strip()
    clear()
    if resposta == "S":
        try:
            diretorio = Path(arquivo)
            diretorio.rmdir()
            print(colorir("Excluido!!!", "verde"))
            escrever_log("sucesso", F"Diretorio {arquivo} excluido com exito")
            time.sleep(3)
        except FileNotFoundError:
            clear()
            erro()
            escrever_log("erro", F"diretorio {arquivo} nao encontrado")
            time.sleep(3)
        except PermissionError:
            escrever_log("erro", F"sem permissao para deletar o diretorio {arquivo}")
            erro()
            time.sleep(3)
        except NotADirectoryError:
            escrever_log("erro", "NotADirectoryError")
            erro()
            time.sleep(3)
        except OSError:
            clear()
            if arquivo == "." or arquivo == "..":
                escrever_log("erro", "nome invalido")
                erro()
                time.sleep(3)
                return
            print(colorir("Diretorio nao esta vazio, deseja mesmo deletar ele com tudo dentro?", "vermelho"))
            escrever_log("aviso", "tentativa falha ao tentar apagar diretorio aparentemente nao vazio")
            res = input(colorir("[S/N]: ", "verde")).upper().strip()
            if res == "S":
                clear()
                try:
                    shutil.rmtree(arquivo)
                    print(colorir("Removido!", "verde"))
                    escrever_log("sucesso", F"diretorio {arquivo} removido com exito")
                    time.sleep(3)
                except FileNotFoundError:
                    escrever_log("erro", F"Diretorio {arquivo} nao encontrado")
                    erro()
                    time.sleep(3)
                except PermissionError:
                    escrever_log("erro", f"erro de permissao ao tentar apagar o diretorio {arquivo}")
                    clear()
                    erro()
                    time.sleep(3)
                except OSError:
                    clear()
                    erro()
                    escrever_log("erro", "OSError")
                    time.sleep(3)

    elif resposta == "N":
        clear()
        print(colorir("OK!!!!", "verde"))
        escrever_log("ok", f"exclusao negada do arquivo {arquivo} em (excluir)")
        time.sleep(3)
    elif resposta == "0":
        print(colorir("voltando...", "verde"))
        escrever_log("abortado", "voltando para painel")
        time.sleep(1)
    else:
        clear()
        erro()
        escrever_log("erro", "escolha nao reconhecida em (excluir)")
        i = input("De ENTER pra continuar... ")

def renomear(file, nome):
    escrever_log("aviso", "funçao (core.py/renomear) ativada")
    clear()
    arquivo = Path(file)
    try:
        arquivo.rename(nome)
        print(colorir("Arquivo renomeado com sucesso!", "verde"))
        escrever_log("sucesso", f" arquivo {arquivo} renomeado com sucesso para {nome}")
        time.sleep(2)
    except IsADirectoryError:
        clear()
        erro()
        escrever_log("erro", "O nome novo era o nome de um diretorio ja existente")
        time.sleep(3)
    except FileNotFoundError:
        clear()
        erro()
        escrever_log("erro", F"Arquivo {file} nao encontrado")
        time.sleep(3)
    except NotADirectoryError:
        clear()
        erro()
        escrever_log("erro", "Arquivo renomeado para nome ja existente")
        time.sleep(3)
    except PermissionError:
        clear()
        erro()
        escrever_log("erro", "erro de permissao")
        time.sleep(3)
    except OSError:
        clear()
        erro()
        escrever_log("erro", "OSError")
        time.sleep(3)

def mover(file, destino):
    escrever_log("aviso", "funçao (core.py/mover) ativada")
    arquivo = Path(file)
    clear()
    print(colorir(F"Deseja mesmo mover o arquivo {file} para {destino}?", "amarelo"))
    print(colorir("ATENÇAO!!!: Essa açao resultara na substituiçao do arquivo caso ele ja existe no seu destino!", "vermelho"))
    decisao = input(colorir("[S/N]: ", "verde")).upper().strip()
    match decisao:
        case "S":
            try:
                shutil.move(arquivo, F"{destino}/")
                print(colorir("Arquivo movido com sucesso!", "verde"))
                escrever_log("sucesso", F"Arquivo {file} movido com sucesso para {destino}")
                time.sleep(3)
            except FileNotFoundError:
                    clear()
                    erro()
                    escrever_log("erro", "arquivo nao encontrado")
                    time.sleep(3)
        case "N":
            print(colorir("OK!!!", "verde"))
            escrever_log("abortado", "decisao abortada em (core.py/movet)")
            time.sleep(3)
        case _:
            clear()
            escrever_log("erro", "decisao nao encontrada")
            print(colorir("DECISAO NAO ENCONTRADA!", "vermelho"))
            time.sleep(3)

def ler(file):
    escrever_log("aviso", "funçao (core.py/ler) ativada")
    arquivo = Path(file)
    try:
        cu = arquivo.read_text(
            encoding="utf-8"
        )
        print("=========CONTEUDO=============\n")
        print(cu)
        print("\n")
        escrever_log("sucesso", F"arquivo {file} lido com sucesso")
        i = input(colorir("Pressione ENTER pra continuar...", "verde"))
    except FileNotFoundError:
        clear()
        erro()
        escrever_log("erro", "arquivo nao encontrado")
        time.sleep(3)       
    except (
        PermissionError,
        UnicodeDecodeError,
        IsADirectoryError,
        NotADirectoryError,
        OSError
    ):
        clear()
        erro()
        escrever_log("erro", F"Nao foi possivel ler o arquivo {arquivo}")
        time.sleep(3)

def pesquisar_ex(extensao):
    escrever_log("aviso", "funçao (core.py/pesquisar_ex) ativada")
    print(colorir("Procurando...", "verde"))
    print(colorir("Aguarde...", "verde"))
    arquivos = []
    try:
        for file in Path.home().rglob(F"*{extensao}"):
            if file.is_file():
                arquivos.append(file)
    except ValueError:
        escrever_log("erro", "ValueError")

    if not arquivos:
        print(colorir("Nenhum arquivo encontrado...", "vermelho"))
        time.sleep(3)
        clear()
    else:
        print(colorir(F"Foram encontrados {len(arquivos)} arquivos com a extensao requisitada!!!\n", "verde"))
        print("================ARQUIVOS===================\n")
        for arquivo in arquivos:
            print(arquivo)
        print(colorir(F"Foram encontrados {len(arquivos)} arquivos com a extensao requisitada!!!\n", "verde"))
        escrever_log("sucesso", "funçao (core.py/pesquisar_ex) foi realizada com exito")
        i = input(colorir("Pressione ENTER pra continuar...", "verde"))
        clear()

def pesquisar_ar(file, sem_extensao=True):
    escrever_log("aviso", "funçao (core.py/pesquisar_ar) ativada")
    if not file:
        print(colorir("Arquivo inaceitavel", "vermelho"))
        escrever_log("erro", "nao foi possivel aceitar o arquivo")
        time.sleep(3)
        return
    print(colorir("Procurando...", "verde"))
    print(colorir("Aguarde...", "verde"))
    arquivos = []

    if sem_extensao:
        for arquivo in Path.cwd().rglob(F"{file}*"):
            if arquivo.is_file():
                arquivos.append(arquivo)

        for arquivo in Path.home().rglob(F"{file}*"):
            if arquivo.is_file() and arquivo not in arquivos:
                arquivos.append(arquivo)

        if not arquivos:
            print(colorir("Nenhum arquivo foi encontrado...", "vermelho"))
            time.sleep(3)
            clear()
        else:
            print("=================ARQUIVOS==============\n")
            for arquivo in arquivos:
                print(arquivo)
    else:
        for arquivo in Path.cwd().rglob(F"{file}"):
            if arquivo.is_file():
                    arquivos.append(arquivo)
        
        for arquivo in Path.home().rglob(F"{file}"):
            if arquivo.is_file() and arquivo not in arquivos:
                arquivos.append(arquivo)
        
        if not arquivos:
            print(colorir("Nenhum arquivo foi encontrado...", "vermelho"))
            time.sleep(3)
            clear()
        else:
            print("=================ARQUIVOS==============\n")
            for arquivo in arquivos:
                print(arquivo)
    print(colorir(F"Foram encontrados {len(arquivos)} arquivos!!!", "verde"))
    escrever_log("sucesso", "funçao (core.py/pesquisar_ar) executada com sucesso")
    i = input(colorir("Pressione ENTER pra continuar...", "verde"))
    clear()

def ver_palavras(palavra):
    escrever_log('aviso', "funçao (core.py/ver_palavras) ativada")
    print(colorir("Procurando...", "verde"))
    print(colorir("Aguarde", "verde"))
    arquivos = []

    for arquivo in Path.home().rglob("*.txt"):
        try:
            if arquivo.is_file() and re.search(F"{palavra}", arquivo.read_text()):
                arquivos.append(arquivo)
        except (UnicodeDecodeError, FileNotFoundError, PermissionError,IsADirectoryError):
            escrever_log("erro", F"erro ao tentar abrir o arquivo {arquivo}")

    if not arquivos:
        print(colorir("Nenhum arquivo foi encontrado...", "vermelho"))
        time.sleep(3)
        clear()
    else:
        print("===================ARQUIVOS=============\n")
        for arquivo in arquivos:
            print(arquivo)
        print(colorir(F"Foram encontrados {len(arquivos)} arquivos contendo a palavra {palavra}", "verde"))
        i = input(colorir("\nPressione ENTER pra continuar...", "verde"))
        clear()
    escrever_log("sucesso", "funçao (core.py/ver_palavras) executada com sucesso")

def escrever(file, escrita):
    escrever_log("aviso", "funçao (core.py/escrever) ativada")
    arquivo = Path(file)
    try:
        with arquivo.open(mode="a", encoding="utf-8") as arq:
            arq.write(escrita + "\n")
    except FileNotFoundError:
        clear()
        erro()
        escrever_log("erro", "caminho nao encontrado")
        time.sleep(3)
        return
    except PermissionError:
        clear()
        erro()
        escrever_log("erro", "PermissionError")
        time.sleep(3)
        return
    except IsADirectoryError:
        clear()
        erro()
        escrever_log("erro", "IsADirectoryError")
        time.sleep(3)
        return
    except NotADirectoryError:
        clear()
        erro()
        escrever_log("erro", "NotADirectoryError")
        time.sleep(3)
        return
    except OSError:
        clear()
        erro()
        escrever_log("erro", "OSError")
        time.sleep(3)
        return
    escrever_log("sucesso", "arquivo escrito com sucesso!")
    print(colorir("Escrito com sucesso!", "verde"))
    time.sleep(2)

if __name__ == "__main__":
    print("Pra biblioteca nao ser executada hahaha")