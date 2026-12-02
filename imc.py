# Aplicacao de IMC com banco de dados SQLite.
# Calcula o IMC do paciente e salva cada calculo no banco (imc.db),
# permitindo consultar o historico depois.

import sqlite3
from datetime import datetime

ARQUIVO_BANCO = "imc.db"


def conectar():
    conexao = sqlite3.connect(ARQUIVO_BANCO)
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS calculos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            peso REAL NOT NULL,
            altura REAL NOT NULL,
            imc REAL NOT NULL,
            classificacao TEXT NOT NULL,
            data TEXT NOT NULL
        )
        """
    )
    return conexao


def calcular_imc(peso, altura):
    return peso / (altura * altura)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"


def salvar_calculo(conexao, nome, peso, altura, imc, classificacao):
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    conexao.execute(
        "INSERT INTO calculos (nome, peso, altura, imc, classificacao, data) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (nome, peso, altura, imc, classificacao, data),
    )
    conexao.commit()


def listar_calculos(conexao):
    cursor = conexao.execute(
        "SELECT id, nome, peso, altura, imc, classificacao, data "
        "FROM calculos ORDER BY id"
    )
    return cursor.fetchall()


def buscar_por_nome(conexao, nome):
    cursor = conexao.execute(
        "SELECT id, nome, peso, altura, imc, classificacao, data "
        "FROM calculos WHERE nome LIKE ? ORDER BY id",
        ("%" + nome + "%",),
    )
    return cursor.fetchall()


def excluir_calculo(conexao, id_calculo):
    cursor = conexao.execute("DELETE FROM calculos WHERE id = ?", (id_calculo,))
    conexao.commit()
    return cursor.rowcount > 0


def ler_numero(mensagem):
    while True:
        valor = input(mensagem).replace(",", ".")
        try:
            numero = float(valor)
            if numero > 0:
                return numero
            print("O valor precisa ser maior que zero.")
        except ValueError:
            print("Valor invalido, tente novamente.")


def mostrar_tabela(registros):
    if not registros:
        print("Nenhum registro encontrado.")
        return

    print(f"{'ID':<4}{'Nome':<20}{'Peso':>8}{'Altura':>8}{'IMC':>8}  {'Classificacao':<20}{'Data'}")
    print("-" * 86)
    for id_calculo, nome, peso, altura, imc, classificacao, data in registros:
        print(
            f"{id_calculo:<4}{nome:<20}{peso:>8.1f}{altura:>8.2f}{imc:>8.2f}  "
            f"{classificacao:<20}{data}"
        )


def opcao_calcular(conexao):
    nome = input("Nome do paciente: ").strip()
    while nome == "":
        nome = input("O nome nao pode ficar vazio. Nome do paciente: ").strip()

    peso = ler_numero("Peso (kg): ")
    altura = ler_numero("Altura (m): ")

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)
    salvar_calculo(conexao, nome, peso, altura, imc, classificacao)

    print(f"\n{nome}, seu IMC e {imc:.2f} ({classificacao}).")
    print("Calculo salvo no banco de dados.")


def opcao_listar(conexao):
    mostrar_tabela(listar_calculos(conexao))


def opcao_buscar(conexao):
    nome = input("Nome (ou parte do nome) do paciente: ").strip()
    mostrar_tabela(buscar_por_nome(conexao, nome))


def opcao_excluir(conexao):
    try:
        id_calculo = int(input("ID do calculo que deseja excluir: "))
    except ValueError:
        print("ID invalido.")
        return

    if excluir_calculo(conexao, id_calculo):
        print("Registro excluido.")
    else:
        print("Nenhum registro com esse ID.")


def main():
    conexao = conectar()

    while True:
        print("\n===== CALCULADORA DE IMC =====")
        print("1 - Calcular IMC")
        print("2 - Listar todos os calculos")
        print("3 - Buscar calculos por paciente")
        print("4 - Excluir um calculo")
        print("0 - Sair")
        opcao = input("Escolha uma opcao: ").strip()
        print()

        if opcao == "1":
            opcao_calcular(conexao)
        elif opcao == "2":
            opcao_listar(conexao)
        elif opcao == "3":
            opcao_buscar(conexao)
        elif opcao == "4":
            opcao_excluir(conexao)
        elif opcao == "0":
            print("Ate mais!")
            break
        else:
            print("Opcao invalida.")

    conexao.close()


if __name__ == "__main__":
    main()
