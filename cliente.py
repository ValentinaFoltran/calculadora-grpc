import grpc

import calculadora_pb2
import calculadora_pb2_grpc


def ler_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def ler_int(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro válido.")


def mostrar_resultado(response):
    print("\n===== RESULTADO =====")
    print("Resultado:", response.resultado)
    print("Mensagem:", response.mensagem)


def gerar_numeros_stream():
    quantidade = ler_int("Quantos números deseja enviar? ")

    for i in range(quantidade):
        numero = ler_float(f"Digite o {i + 1}º número: ")
        yield calculadora_pb2.NumeroRequest(numero=numero)


def menu():
    print("\n===== CALCULADORA gRPC =====")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Calcular potência")
    print("6 - Calcular raiz quadrada")
    print("7 - Somar números com Client Streaming")
    print("8 - Gerar tabuada com Server Streaming")
    print("9 - Calcular média móvel com Bidirectional Streaming")
    print("0 - Sair")


def executar_cliente():
    try:
        canal = grpc.insecure_channel("localhost:50051")
        stub = calculadora_pb2_grpc.CalculadoraStub(canal)

        while True:
            menu()
            opcao = input("Escolha uma opção: ")

            try:
                if opcao == "1":
                    n1 = ler_float("Digite o primeiro número: ")
                    n2 = ler_float("Digite o segundo número: ")

                    response = stub.Somar(
                        calculadora_pb2.OperacaoRequest(
                            numero1=n1,
                            numero2=n2
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "2":
                    n1 = ler_float("Digite o primeiro número: ")
                    n2 = ler_float("Digite o segundo número: ")

                    response = stub.Subtrair(
                        calculadora_pb2.OperacaoRequest(
                            numero1=n1,
                            numero2=n2
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "3":
                    n1 = ler_float("Digite o primeiro número: ")
                    n2 = ler_float("Digite o segundo número: ")

                    response = stub.Multiplicar(
                        calculadora_pb2.OperacaoRequest(
                            numero1=n1,
                            numero2=n2
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "4":
                    n1 = ler_float("Digite o primeiro número: ")
                    n2 = ler_float("Digite o segundo número: ")

                    response = stub.Dividir(
                        calculadora_pb2.OperacaoRequest(
                            numero1=n1,
                            numero2=n2
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "5":
                    base = ler_float("Digite a base: ")
                    expoente = ler_float("Digite o expoente: ")

                    response = stub.CalcularPotencia(
                        calculadora_pb2.PotenciaRequest(
                            base=base,
                            expoente=expoente
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "6":
                    numero = ler_float("Digite o número: ")

                    response = stub.CalcularRaizQuadrada(
                        calculadora_pb2.RaizRequest(
                            numero=numero
                        )
                    )

                    mostrar_resultado(response)

                elif opcao == "7":
                    response = stub.SomarStream(gerar_numeros_stream())
                    mostrar_resultado(response)

                elif opcao == "8":
                    numero = ler_int("Digite o número para gerar a tabuada: ")

                    respostas = stub.GerarTabuada(
                        calculadora_pb2.TabuadaRequest(
                            numero=numero
                        )
                    )

                    print("\n===== TABUADA =====")
                    for resposta in respostas:
                        print(resposta.linha)

                elif opcao == "9":
                    respostas = stub.CalcularMediaMovel(gerar_numeros_stream())

                    print("\n===== MÉDIAS PARCIAIS =====")
                    for resposta in respostas:
                        print(f"{resposta.mensagem} Resultado: {resposta.resultado}")

                elif opcao == "0":
                    print("Encerrando cliente...")
                    break

                else:
                    print("Opção inválida. Tente novamente.")

            except grpc.RpcError as erro:
                print("\nErro na chamada gRPC:")
                print("Código:", erro.code())
                print("Detalhes:", erro.details())

    except Exception as erro:
        print("Erro ao conectar com o servidor.")
        print("Verifique se o servidor está rodando.")
        print("Detalhes:", erro)


if __name__ == "__main__":
    executar_cliente()