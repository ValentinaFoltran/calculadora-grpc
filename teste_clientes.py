import grpc
import threading

import calculadora_pb2
import calculadora_pb2_grpc


def criar_stub():
    canal = grpc.insecure_channel("localhost:50051")
    return calculadora_pb2_grpc.CalculadoraStub(canal)


def cliente_1():
    try:
        stub = criar_stub()

        print("\n[CLIENTE 1] Testando operação Somar...")

        resposta = stub.Somar(
            calculadora_pb2.OperacaoRequest(numero1=10, numero2=5)
        )

        assert resposta.resultado == 15

        print("[CLIENTE 1] Soma validada com sucesso.")
        print("[CLIENTE 1] Resultado:", resposta.resultado)

    except grpc.RpcError as erro:
        print("[CLIENTE 1] Erro na chamada gRPC:")
        print("[CLIENTE 1] Código:", erro.code())
        print("[CLIENTE 1] Detalhes:", erro.details())

    except AssertionError:
        print("[CLIENTE 1] Erro: resultado da soma diferente do esperado.")


def cliente_2():
    try:
        stub = criar_stub()

        print("\n[CLIENTE 2] Testando operação GerarTabuada...")

        respostas = stub.GerarTabuada(
            calculadora_pb2.TabuadaRequest(numero=5)
        )

        linhas = [resposta.linha for resposta in respostas]

        assert len(linhas) == 10
        assert linhas[0] == "5 x 1 = 5"
        assert linhas[-1] == "5 x 10 = 50"

        print("[CLIENTE 2] Tabuada validada com sucesso.")
        for linha in linhas:
            print("[CLIENTE 2]", linha)

    except grpc.RpcError as erro:
        print("[CLIENTE 2] Erro na chamada gRPC:")
        print("[CLIENTE 2] Código:", erro.code())
        print("[CLIENTE 2] Detalhes:", erro.details())

    except AssertionError:
        print("[CLIENTE 2] Erro: tabuada retornada diferente do esperado.")


def testar_divisao_por_zero():
    try:
        stub = criar_stub()

        print("\n[TESTE ERRO] Testando divisão por zero...")

        stub.Dividir(
            calculadora_pb2.OperacaoRequest(numero1=10, numero2=0)
        )

        print("[TESTE ERRO] Erro: a divisão por zero deveria ter falhado.")

    except grpc.RpcError as erro:
        assert erro.code() == grpc.StatusCode.INVALID_ARGUMENT

        print("[TESTE ERRO] Divisão por zero tratada corretamente.")
        print("[TESTE ERRO] Código:", erro.code())
        print("[TESTE ERRO] Detalhes:", erro.details())


def executar_teste():
    print("Iniciando teste real com múltiplos clientes gRPC...")

    thread_cliente_1 = threading.Thread(target=cliente_1)
    thread_cliente_2 = threading.Thread(target=cliente_2)

    thread_cliente_1.start()
    thread_cliente_2.start()

    thread_cliente_1.join()
    thread_cliente_2.join()

    testar_divisao_por_zero()

    print("\nTeste finalizado.")


if __name__ == "__main__":
    executar_teste()