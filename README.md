# Unimar Works — Redes de Computadores

Exercícios em Python da disciplina de Redes de Computadores: código de Hamming (geração e correção de erro), distância de Hamming e sockets TCP/UDP cliente-servidor.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

> Contexto: atividades feitas em abril de 2022 na disciplina de Redes de Computadores do curso de Análise e Desenvolvimento de Sistemas da Unimar. Projeto de estudo mantido como registro de aprendizado.

## Sobre

O repositório reúne dois temas da disciplina:

- **Detecção e correção de erros.** `hamming.py` gera o código de Hamming de uma sequência de bits, calculando quantos bits de paridade são necessários e posicionando-os nas potências de 2. Ele também faz o caminho inverso: recalcula as paridades de um código recebido e informa a posição do bit com erro. `hamming_dist.py` calcula a distância de Hamming entre dois inteiros, isto é, quantos bits diferem, usando XOR.
- **Comunicação em rede.** Pares de cliente e servidor com a biblioteca `socket` do Python: um servidor TCP de eco e uma troca de mensagens via UDP, ambos em `localhost`.

Só a biblioteca padrão é usada. Não há dependências externas.

## Funcionalidades

- Geração de código de Hamming para uma sequência binária de qualquer tamanho
- Verificação de um código de Hamming com indicação da posição do bit errado (posições contadas da direita para a esquerda, começando em 1)
- Distância de Hamming entre dois inteiros de até 32 bits
- Servidor TCP de eco e cliente TCP
- Servidor e cliente UDP trocando uma mensagem

## Demonstração

Saída real dos scripts:

```text
$ python3 hamming/hamming.py      # opção 1, entrada 1011
Seu código de Hamming gerado: 1010101

$ python3 hamming/hamming.py      # opção 2, entrada 1010111 (bit 2 invertido)
Erro encontrado na posição:  2

$ python3 hamming/hamming_dist.py # distância entre 30 e 50
3

$ python3 tcp_udp/server.py & python3 tcp_udp/cliente.py
Esperando conexão
Você está conectado ('127.0.0.1', 49488)
Mensagem recebida: Ola mundo
```

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3 (somente biblioteca padrão) |
| Rede | `socket` (TCP `SOCK_STREAM` e UDP `SOCK_DGRAM`) |

## Estrutura do projeto

```
Unimar_works/
├── hamming/
│   ├── hamming.py        # gera e verifica código de Hamming (menu interativo)
│   └── hamming_dist.py   # distância de Hamming entre dois inteiros
└── tcp_udp/
    ├── server.py         # servidor TCP de eco (127.0.0.1:50007)
    ├── cliente.py        # cliente TCP
    ├── udp_server.py     # servidor UDP (127.0.0.1:9999)
    └── udp_cliente.py    # cliente UDP
```

## Como executar

### Pré-requisitos

Python 3.8 ou superior.

### Código de Hamming

```bash
python3 hamming/hamming.py
# escolha 1 para gerar ou 2 para verificar, depois digite os bits (ex.: 1011)

python3 hamming/hamming_dist.py
```

### Sockets

Abra dois terminais. Inicie o servidor primeiro:

```bash
# TCP
python3 tcp_udp/server.py     # terminal 1
python3 tcp_udp/cliente.py    # terminal 2

# UDP
python3 tcp_udp/udp_server.py   # terminal 1
python3 tcp_udp/udp_cliente.py  # terminal 2
```

## Autor

**Eduardo Lázaro** — [GitHub](https://github.com/EduardoLazaroo) · [LinkedIn](https://www.linkedin.com/in/eduardo-lazaro666/)

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
