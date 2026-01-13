from case_3s.functions import (
    starts_with_B_ends_with_A,
    sequence_value,
    board_game_stats,
    calculate_benefits,
)


def menu():
    print("\n=== MENU ===")
    print("1 - Verificar string")
    print("2 - Valor da sequência")
    print("3 - Jogo do tabuleiro")
    print("4 - Calcular benefícios")
    print("0 - Sair")


def main():
    while True:
        menu()
        option = input("Escolha uma opção: ")

        if option == "1":
            text = input("Digite uma string: ")
            print("Resultado:", starts_with_B_ends_with_A(text))

        elif option == "2":
            try:
                n = int(input("Digite um número inteiro: "))
                print("Resultado:", sequence_value(n))
            except ValueError:
                print("Erro: digite um número válido")

        elif option == "3":
            try:
                currentIsLot = int(input("Digite o número de casas: "))
                print("Resultado:", board_game_stats(currentIsLot))
            except ValueError:
                print("Erro: digite um número válido")

        elif option == "4":
            try:
                salary = float(input("Digite o salário: "))
                months_worked = int(input("Digite os meses trabalhados (0-12): "))
                months_in_year = int(input("Digite os meses no ano para cálculo (0-12): "))
                print("Resultado:", calculate_benefits(salary, months_worked, months_in_year))
            except ValueError:
                print("Erro: digite um valor numérico")

        elif option == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
