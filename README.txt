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

No diretório onde estão todos os ficheiros `.py`, executar o ficheiro
principal com Python 3:
    python3 prog.py produtos.txt

Depois de carregada a base de dados, o programa apresenta o menu principal 
e pede os dados necessários em cada opção (por exemplo, o código do produto 
e a quantidade). 
Não é necessária qualquer instalação de pacotes ou bibliotecas externas.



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

Adicionar produto ao carrinho de compras - Completa.
Implementada em `adicionar.py` (`add`). Pede o código do produto e a
quantidade, valida que o código existe no catálogo e que a quantidade é um
número inteiro positivo, e soma a quantidade à que já estiver no carrinho
para esse produto. Não permite adicionar mais unidades do que o stock
disponível, considerando também as unidades já no carrinho, e confirma a
adição com o nome do produto e a quantidade adicionada.

Consultar o carrinho de compras - Completa.
Implementada em `adicionar.py` (`ver_carrinho`). Mostra, por produto, o
código, o nome, a quantidade, o preço unitário e o subtotal, indicando o
valor do desconto quando aplicável, e apresenta o total a pagar. Se o
carrinho estiver vazio, informa que não há produtos. Produtos que já não
estejam no catálogo são assinalados como indisponíveis, sem interromper a
listagem dos restantes.

Aplicar descontos por quantidade - Completa.
Implementada em `adicionar.py` (`calcular_desconto`) e usada tanto na
consulta do carrinho (`ver_carrinho`) como no pagamento (`pagamento.py`).
Aplica um desconto de 10% ao subtotal de um produto quando a quantidade
desse produto no carrinho é igual ou superior a 5 unidades; abaixo de 5
unidades não há desconto. O valor do desconto e o subtotal já com desconto
são apresentados ao utilizador.

Pagar e emitir fatura - Completa.
Implementada em `pagamento.py` (`pagamento`). Se o carrinho estiver vazio,
informa que não há nada para pagar. Caso contrário, emite uma fatura com
os produtos agrupados por categoria, indicando por produto a quantidade,
o preço unitário, o desconto aplicado e o subtotal, seguida do subtotal de
cada categoria e do total a pagar. Depois do pagamento, atualiza o stock
de cada produto comprado, limpa o carrinho para a próxima compra e confirma
que o pagamento foi concluído.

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

Remover produtos do carrinho - Completa.
Implementada em `adicionar.py` (`remove`). Mostra primeiro o conteúdo do
carrinho e pede o código do produto a remover. Permite remover apenas
algumas unidades ou, deixando a quantidade em branco e premindo Enter,
remover todas as unidades desse produto. Valida que o produto está no
carrinho e que a quantidade a remover é um número inteiro positivo; se a
quantidade indicada for igual ou superior à quantidade no carrinho, remove
o produto por completo. Se o carrinho estiver vazio, informa que não há
produtos para remover.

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

Consultar: 
Experimentar todos os filtros (categoria, nome, preço maximo, produto em stock)

Adicionar ao carrinho: 
Código inexistente, quantidade inválida, quantidade superior ao stock, quantidade igual ao stock, 
adicionar um produto ja no carrinho 

Remover do carrinho: 
Se o carrinho estiver vazio aparece carrinho vazio, produto que nao esteja no carrinho, remover so 
algumas unidades, remover todas as unidades(campo em branco), quantidade a remover maior ou
igual à existente.

Ver carrinho: 
vazio, produto com desconto(≥5 unidades) e sem desconto(<5 unidades).

Pagar: 
carrinho vazio, produtos de várias categorias (agrupamento, subtotais por categoria, total geral, desconto),
stock reduzido e carrinho limpo após o pagamento, tentar comprar mais do que o stock já reduzido.

Terminar e guardar: 
Gravar no ficheiro original (Enter), gravar noutro ficheiro, mantendo o original intacto.

Robustez: opção de menu inválida em qualquer sub-menu.



