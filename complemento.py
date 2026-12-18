from datetime import datetime
from pathlib import Path
import os

def colorir(mensagem, c, printar=False):
    cores = {
        "preto": 30,
        "vermelho": 31,
        "verde": 32,
        "amarelo": 33,
        "azul": 34,
        "magenta": 35,
        "ciano": 36,
        "branco": 37
    }
    cor = c.lower().strip()
    if cor not in cores:
        raise ValueError("COR NAO ENCONTRADA!!")

    if printar:
        print(F"\033[{cores[cor]}m{mensagem}\033[0m")
    else:
        return F"\033[{cores[cor]}m{mensagem}\033[0m"

def rgb(mensagem, r,g,b): return F"\033[38;2;{r};{g};{b}m{mensagem}\033[0m"
def clear(): return os.system("cls" if os.name == "nt" else "clear")
def tempo(): return datetime.now().strftime("%D: [%Hh: %Mm: %Ss]")
def log(tipo, mensagem): return F"({tempo()}): [{tipo.upper()}] >>> {mensagem}"
def erro(): return colorir("Falha ao realizar operaçao solicitada, para mais detalhes verifique os logs", "vermelho", printar=True)

def escrever_log(tip,men):
    os.chdir(Path(__file__).parent)
    try:
        arq = Path("logs.txt")
        with arq.open(mode="x", encoding="utf-8") as arquivo:
            arquivo.write(
                log(tip, men) + "\n"
            )
    except FileExistsError:
        with arq.open(mode="a", encoding="utf-8") as arquivo:
            arquivo.write(
                log(tip, men) + "\n"
            )

opcoes = {
    "1": "Criar arquivo/diretorio",
    "2": "Excluir diretorio",
    "3": "Renomear um arquivo",
    "4": "Mover um arquivo",
    "5": "Ler o conteudo de um arquivo",
    "6": "Pesquisar arquivos por extensao",
    "7": "Pesquisar arquivo por nome (com ou sem extensao)",
    "8": "Descobrir quais arquivos contem a palavra requisitada",
    "9": "Escrever alguma coisa em um arquivo",
    "EX": "Sair da ferramenta"
}

if __name__ == "__main__":
    print("la ele")