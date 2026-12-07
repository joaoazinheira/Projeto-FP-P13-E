# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P13E 
Filipe dos Santos Gonçalves (131970)
João Maria Anastácio Azinheira (125085)

## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não é necessária qualquer instalação de pacotes ou bibliotecas externas.
O programa foi desenvolvido apenas com Python 3 e a sua biblioteca padrão
(módulo `sys`), estando organizado de forma modular nos seguintes ficheiros:

- prog.py       (menu principal e controlo de execução)
- dados.py      (leitura e gravação da base de dados de produtos)
- catalogo.py   (listagem e filtros de consulta de produtos)
- adicionar.py  (gestão do carrinho: adicionar, remover, ver e descontos)
- pagamento.py  (emissão de fatura, atualização de stock e limpeza do carrinho)

Todos os ficheiros `.py` devem permanecer no mesmo diretório.

## Executar o programa

(Coloque aqui instruções para executar o programa, exemplos de linhas de
comando, descrição dos argumentos, etc.)

...


## Funcionalidades base

(Para cada funcionalidade pedida no enunciado, indique se foi implementada
completa ou parcialmente, e pode acrescentar outras informações relevantes.)

Ler a base de dados de produtos - Completa.
Implementada em `dados.py` (`carregar_produtos`). Lê o ficheiro separado por
tabulações, salta o cabeçalho, ignora linhas vazias e armazena os produtos
num dicionário indexado pelo código (com nome, categoria, preço e stock).
Inclui tratamento de erros para ficheiro inexistente (`FileNotFoundError`)
e formato inválido (`ValueError`).

Consultar produtos disponíveis - Completa.
Implementada em `catalogo.py` (`consultar_catalogo` e `listar_produtos`).
Apresenta o catálogo em tabela alinhada e disponibiliza um sub-menu com
listagem completa e filtros por categoria (ignora maiúsculas/minúsculas),
por nome (pesquisa parcial), por preço máximo (aceita vírgula ou ponto e
valida valores negativos/inválidos) e apenas produtos com stock disponível.

Adicionar produto ao carrinho de compras -

Consultar o carrinho de compras -

Aplicar descontos por quantidade -

Pagar e emitir fatura -

Terminar e guardar o stock - Completa.
Implementada na opção `0` de `prog.py` em conjunto com `guardar_produtos`
(`dados.py`). Pede o ficheiro de destino (premir Enter mantém o ficheiro
original), grava os dados atualizados no mesmo formato original com cabeçalho
e preços a duas casas decimais, trata erros de escrita (`OSError`) e só
encerra o programa se a gravação tiver sucesso.

Interface e robustez - Menus intuitivos em ciclos `while True` com proteção contra opções inválidas,
inputs não numéricos, valores negativos ou nulos, códigos inexistentes,
excesso de stock, carrinho vazio e erros de leitura/escrita de ficheiros.



## Funcionalidades extra

(Descreva aqui quaisquer funcionalidades ou aspetos extra que tenha
acrescentado no seu trabalho.)

Remover produtos do carrinho - 

Escolha do ficheiro de gravação ao sair - Completa.
Ao encerrar o programa, o utilizador pode gravar o stock atualizado num novo
ficheiro (útil para testes sem sobrescrever o original) ou premir Enter para
atualizar diretamente o ficheiro carregado no arranque.

Filtros avançados no catálogo - Completa.
Para além da consulta geral, o catálogo permite filtrar por nome parcial,
categoria, preço máximo e disponibilidade de stock, reutilizando sempre a
mesma tabela formatada.


## Casos de teste

(Coloque aqui sugestões de casos de teste, que entenda serem relevantes para
demonstrar a correção e robustez e funcionalidades do seu programa.)

...

