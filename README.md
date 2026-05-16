\# Calculadora Distribuída com gRPC



Este projeto implementa uma calculadora distribuída utilizando gRPC em Python.



O sistema possui um servidor responsável por processar operações matemáticas requisitadas por clientes remotos. O cliente possui uma interface interativa via terminal, com menu numerado, validação de entrada, exibição formatada dos resultados e tratamento de erros.



\## Objetivo



Desenvolver um sistema de calculadora distribuída utilizando gRPC, no qual um servidor processa operações matemáticas solicitadas por clientes remotos.



\## Funcionalidades



O serviço `Calculadora` possui os seguintes RPCs:



\- `Somar`: recebe dois números e retorna a soma.

\- `Subtrair`: recebe dois números e retorna a diferença.

\- `Multiplicar`: recebe dois números e retorna o produto.

\- `Dividir`: recebe dois números e retorna o quociente, com tratamento para divisão por zero.

\- `CalcularPotencia`: recebe base e expoente e retorna a potência.

\- `CalcularRaizQuadrada`: recebe um número e retorna sua raiz quadrada.

\- `SomarStream`: recebe um fluxo de números e retorna a soma total.

\- `GerarTabuada`: recebe um número e retorna a tabuada de 1 a 10 em formato de stream.

\- `CalcularMediaMovel`: recebe um fluxo de números e retorna as médias parciais.



\## Tipos de comunicação gRPC utilizados



\- Unary RPC: utilizado nas operações básicas, potência e raiz quadrada.

\- Client Streaming: utilizado em `SomarStream`.

\- Server Streaming: utilizado em `GerarTabuada`.

\- Bidirectional Streaming: utilizado em `CalcularMediaMovel`.



\## Tecnologias utilizadas



\- Python

\- gRPC

\- Protocol Buffers



\## Estrutura do projeto



```text

ex03-grpc/

│

├── calculadora.proto

├── calculadora\_pb2.py

├── calculadora\_pb2\_grpc.py

├── servidor.py

├── cliente.py

├── teste\_clientes.py

├── README.md

└── .gitignore

```



\## Instalação



Para executar o projeto, é recomendado criar um ambiente virtual.



\### Criar ambiente virtual



No Windows:



```bash

python -m venv venv

```



\### Ativar ambiente virtual



No Windows PowerShell:



```bash

venv\\Scripts\\activate

```



Caso o PowerShell bloqueie a execução de scripts, execute antes:



```bash

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

```



Depois tente ativar novamente:



```bash

venv\\Scripts\\activate

```



\## Instalar dependências



Com o ambiente virtual ativado, execute:



```bash

pip install grpcio grpcio-tools

```



\## Gerar os arquivos gRPC



Caso seja necessário gerar novamente os arquivos `calculadora\_pb2.py` e `calculadora\_pb2\_grpc.py`, execute:



```bash

python -m grpc\_tools.protoc -I. --python\_out=. --grpc\_python\_out=. calculadora.proto

```



Esse comando gera os arquivos Python a partir do arquivo `calculadora.proto`.



\## Executar o servidor



Em um terminal, execute:



```bash

python servidor.py

```



O servidor será iniciado na porta `50051` e ficará aguardando conexões dos clientes.



\## Executar o cliente



Em outro terminal, execute:



```bash

python cliente.py

```



O cliente exibirá um menu interativo com as opções da calculadora.



\## Validação com dois clientes



A validação pode ser feita de duas formas.



\### Forma 1: manualmente



Abra três terminais:



Terminal 1:



```bash

python servidor.py

```



Terminal 2:



```bash

python cliente.py

```



Terminal 3:



```bash

python cliente.py

```



Dessa forma, o mesmo cliente é executado em dois terminais diferentes, representando dois clientes conectados ao servidor.



\### Forma 2: teste automatizado



Também foi criado o arquivo `teste\_clientes.py`, que simula múltiplos clientes realizando chamadas reais ao servidor gRPC.



Primeiro, execute o servidor:



```bash

python servidor.py

```



Depois, em outro terminal, execute:



```bash

python teste\_clientes.py

```



Esse arquivo executa chamadas simultâneas usando threads:



\- Cliente 1 realiza uma soma.

\- Cliente 2 solicita a geração da tabuada.

\- Também é realizado um teste de erro com divisão por zero.



Esse teste demonstra que o servidor consegue atender mais de um cliente e tratar erros de chamada gRPC.



\## Validações implementadas no cliente



O cliente possui:



\- Menu com opções numeradas.

\- Entrada de dados com validação.

\- Exibição formatada dos resultados.

\- Tratamento de erros de chamadas gRPC.

\- Tratamento de erros de conexão com o servidor.



\## Tratamento de erros



Foram implementados tratamentos para:



\- Divisão por zero.

\- Raiz quadrada de número negativo.

\- Entrada inválida de dados.

\- Erros de conexão ou chamadas gRPC.



