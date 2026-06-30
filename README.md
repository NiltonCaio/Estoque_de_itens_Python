README gerado por IA com tratamento (revisado)

# Sistema de Gestão de Estoque

Este é um sistema de gestão de estoque simplificado desenvolvido em Python como parte de uma atividade acadêmica. O programa roda diretamente no terminal e permite o gerenciamento dinâmico de quantidades de produtos pré-cadastrados (livros), simulando operações básicas de entrada (abastecimento) e saída (venda).

## 🚀 Funcionalidades

O sistema opera em um loop contínuo (`while True`) apresentando um menu interativo com as seguintes opções:

1. **Visualizar Estoque:** Lista todos os produtos cadastrados no sistema, exibindo o nome, a quantidade atualizada e o preço unitário formatado.
2. **Entrada de Produto (Abastecer):** Permite adicionar unidades ao estoque de um produto existente. Conta com validação para garantir que apenas valores maiores que zero sejam adicionados.
3. **Saída de Produto (Vender):** Permite retirar unidades do estoque. O sistema valida se a quantidade solicitada é maior que zero e se há saldo suficiente em estoque antes de concluir a operação.
4. **Encerrar Programa:** Finaliza a execução do sistema com uma mensagem de despedida.

## 🛠️ Detalhes Técnicos e Boas Práticas

* **Estrutura de Dados:** Utilização de dicionários aninhados (`dict`) para simular o banco de dados em memória (`current_stock`), permitindo buscas rápidas e manipulação eficiente dos atributos (`quantidade` e `preco`).
* **Tratamento de Erros (`Try/Except`):** O sistema previne falhas críticas capturando exceções do tipo `ValueError` caso o usuário digite letras ou caracteres inválidos onde o programa espera números inteiros.
* **Tratamento de Strings:** Uso dos métodos `.strip().capitalize()` para padronizar a entrada do usuário, evitando que espaços em branco ou variações de maiúsculas/minúsculas impeçam a localização correta do produto.

## 📋 Pré-requisitos

Para executar este projeto, você só precisa ter o Python 3 instalado em sua máquina.

## 🔧 Como Executar

1. Clone ou baixe o arquivo `estoque.py`.
2. Abra o terminal ou prompt de comando na pasta onde o arquivo está salvo.
3. Execute o comando:
   ```bash
   python estoque.py
