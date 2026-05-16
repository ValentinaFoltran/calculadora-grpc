import grpc
from concurrent import futures
import math

import calculadora_pb2
import calculadora_pb2_grpc


class CalculadoraService(calculadora_pb2_grpc.CalculadoraServicer):

    def Somar(self, request, context):
        resultado = request.numero1 + request.numero2
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Soma realizada com sucesso."
        )

    def Subtrair(self, request, context):
        resultado = request.numero1 - request.numero2
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Subtração realizada com sucesso."
        )

    def Multiplicar(self, request, context):
        resultado = request.numero1 * request.numero2
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Multiplicação realizada com sucesso."
        )

    def Dividir(self, request, context):
        if request.numero2 == 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("Erro: divisão por zero não é permitida.")
            return calculadora_pb2.ResultadoResponse()

        resultado = request.numero1 / request.numero2
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Divisão realizada com sucesso."
        )

    def CalcularPotencia(self, request, context):
        resultado = math.pow(request.base, request.expoente)
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Potência calculada com sucesso."
        )

    def CalcularRaizQuadrada(self, request, context):
        if request.numero < 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("Erro: não é possível calcular raiz quadrada de número negativo.")
            return calculadora_pb2.ResultadoResponse()

        resultado = math.sqrt(request.numero)
        return calculadora_pb2.ResultadoResponse(
            resultado=resultado,
            mensagem="Raiz quadrada calculada com sucesso."
        )

    def SomarStream(self, request_iterator, context):
        soma = 0

        for request in request_iterator:
            soma += request.numero

        return calculadora_pb2.ResultadoResponse(
            resultado=soma,
            mensagem="Soma do stream realizada com sucesso."
        )

    def GerarTabuada(self, request, context):
        numero = request.numero

        for i in range(1, 11):
            linha = f"{numero} x {i} = {numero * i}"
            yield calculadora_pb2.TabuadaResponse(linha=linha)

    def CalcularMediaMovel(self, request_iterator, context):
        soma = 0
        quantidade = 0

        for request in request_iterator:
            soma += request.numero
            quantidade += 1
            media = soma / quantidade

            yield calculadora_pb2.ResultadoResponse(
                resultado=media,
                mensagem=f"Média parcial após {quantidade} número(s)."
            )


def iniciar_servidor():
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    calculadora_pb2_grpc.add_CalculadoraServicer_to_server(
        CalculadoraService(),
        servidor
    )

    servidor.add_insecure_port("[::]:50051")
    servidor.start()

    print("Servidor gRPC da Calculadora iniciado na porta 50051.")
    print("Aguardando clientes...")

    servidor.wait_for_termination()


if __name__ == "__main__":
    iniciar_servidor()