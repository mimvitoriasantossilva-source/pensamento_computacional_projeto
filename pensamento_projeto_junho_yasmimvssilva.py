'''
Isso é um bloco de comentário

Projeto Padaria:


>PD (Como dono do negócio: Eu quero criar um sistema de vendas para a padaria,
para que os clientes possam comprar nossos produtos online e para que eu consiga contolar
as vendas e os produtos disponíveis.)

>QA (Como cliente: Eu quero poder ter facilidade para comprar os produtos da padaria online,
para que eu possa economizar tempo e evitar filas.)

>Tech (Como programador: Eu quero criar um sistema de vendas para que eu possa desenvolver
minhas habilidades de programação e criar um projeto útil para a padaria.)

>Dev (Como programador: quero um sistema de vendas para a padaria para que eu possa
implementar as funcionalidades necessárias, como cadastro de produtos, gerenciamento de estoque
e processamento de pedidos, utilizando as melhores práticas de desenvolvimento de software.)

>Uk (Como designer de experiêcia do usuário: Eu quero um sistema de vendas para a padaria
para que eu possa criar uma interface intuitiva e agradável para os clientes,
facilitando a navigation e a realização de compras online.)

>IA (Como análise de dados: Eu quero um sistema de vendas para a padaria para que eu possa coletar
e analisar os dados de vendas, identificar padrões de compra e fornecer insights para melhorar
as estratégias de marketing e vendas da padaria.)

>>Criar um aplicativo, sistema CLT - Command Line Interface, ou seja, um sistema que funcione no
terminal, sem interface gráfica.
>>Completar e Implementar o app

'''

# Inicializando as variáveis com os 5 produtos (Valores corrigidos para tipos numéricos)
p1_nome = 'Pão Francês'
p1_descricao = 'Pão Francês feito na hora!'
p1_validade = '04-07-2026'
p1_estoque = 50
p1_preco = 1.50

p2_nome = 'Croissant'
p2_descricao = 'Croissant de queijo'
p2_validade = '04-07-2026'
p2_estoque = 30
p2_preco = 8.00

p3_nome = 'Sonho'
p3_descricao = 'Sonho pequeno, Recheado - creme'
p3_validade = '04-07-2026'
p3_estoque = 20
p3_preco = 6.00

p4_nome = 'Café'
p4_descricao = 'Café expresso. 300ml. Feito na Hora!'
p4_validade = '08-07-2026'
p4_estoque = 40
p4_preco = 10.00

p5_nome = 'Suco de laranja'
p5_descricao = 'Suco natural. 300ml.' 
p5_validade = '08-07-2026'
p5_estoque = 40
p5_preco = 10.00

# Variável para armazenar o valor da última venda financeira realizada
ultima_venda_valor = 0.0

while True:
    print('\n---------------------------------------------------')
    print('Bem vindo ao sistema de vendas - Padaria\n')
    print('1. Cadastrar Produto')
    print('2. Listar Produtos')
    print('3. Excluir Produto')
    print('4. Pesquisar Produto')
    print('5. Realizar Venda')
    print('6. Suporte ao cliente')
    print('7. Cancelar venda')
    print('8. Relatório Técnico / Resumo do Caixa')
    print('9. Informações do Desenvolvedor')
    print('0. Sair')
    print('---------------------------------------------------\n')

    opcao = input('Digite a opção desejada: ')

    # 1. CADASTRAR PRODUTO (Expandido para 5 vagas)
    if opcao == '1':
        print('\nOpção 1 selecionada: Cadastrando Produtos...')
        
        if p1_nome == '':
            p1_nome = input('Digite o nome do produto: ')
            p1_descricao = input('Digite a descrição do produto: ')
            p1_validade = input('Digite a validade do produto: ')
            p1_estoque = int(input('Digite a quantidade em estoque: '))
            p1_preco = float(input('Digite o preço do produto: '))
            print(f'\n✨ Produto ({p1_nome}) cadastrado na vaga 1!')

        elif p2_nome == '':
            p2_nome = input('Digite o nome do produto: ')
            p2_descricao = input('Digite a descrição do produto: ')
            p2_validade = input('Digite a validade do produto: ')
            p2_estoque = int(input('Digite a quantidade em estoque: '))
            p2_preco = float(input('Digite o preço do produto: '))
            print(f'\n✨ Produto ({p2_nome}) cadastrado na vaga 2!')

        elif p3_nome == '':
            p3_nome = input('Digite o nome do produto: ')
            p3_descricao = input('Digite a descrição do produto: ')
            p3_validade = input('Digite a validade do produto: ')
            p3_estoque = int(input('Digite a quantidade em estoque: '))
            p3_preco = float(input('Digite o preço do produto: '))
            print(f'\n✨ Produto ({p3_nome}) cadastrado na vaga 3!')

        elif p4_nome == '':
            p4_nome = input('Digite o nome do produto: ')
            p4_descricao = input('Digite a descrição do produto: ')
            p4_validade = input('Digite a validade do produto: ')
            p4_estoque = int(input('Digite a quantidade em estoque: '))
            p4_preco = float(input('Digite o preço do produto: '))
            print(f'\n✨ Produto ({p4_nome}) cadastrado na vaga 4!')

        elif p5_nome == '':
            p5_nome = input('Digite o nome do produto: ')
            p5_descricao = input('Digite a descrição do produto: ')
            p5_validade = input('Digite a validade do produto: ')
            p5_estoque = int(input('Digite a quantidade em estoque: '))
            p5_preco = float(input('Digite o preço do produto: '))
            print(f'\n✨ Produto ({p5_nome}) cadastrado na vaga 5!')
        else:
            print('\n❌ Todas as vagas de produtos estão cheias!')

    # 2. LISTAR PRODUTOS (Expandido para 5 vagas)
    elif opcao == '2':
        print('\nOpção 2 selecionada: Listando Produtos...')
        
        if p1_nome == '' and p2_nome == '' and p3_nome == '' and p4_nome == '' and p5_nome == '':
            print('Nenhum produto cadastrado no sistema ainda.')
        else:
            if p1_nome != '':
                print(f'Nome: {p1_nome} | Preço: R$ {p1_preco:.2f} | Estoque: {p1_estoque} unid.')
                print(f'Validade: {p1_validade} | Descrição: {p1_descricao}')
                print('-' * 30)

            if p2_nome != '':
                print(f'Nome: {p2_nome} | Preço: R$ {p2_preco:.2f} | Estoque: {p2_estoque} unid.')
                print(f'Validade: {p2_validade} | Descrição: {p2_descricao}')
                print('-' * 30)

            if p3_nome != '':
                print(f'Nome: {p3_nome} | Preço: R$ {p3_preco:.2f} | Estoque: {p3_estoque} unid.')
                print(f'Validade: {p3_validade} | Descrição: {p3_descricao}')
                print('-' * 30)      

            if p4_nome != '':
                print(f'Nome: {p4_nome} | Preço: R$ {p4_preco:.2f} | Estoque: {p4_estoque} unid.')
                print(f'Validade: {p4_validade} | Descrição: {p4_descricao}')
                print('-' * 30)      

            if p5_nome != '':
                print(f'Nome: {p5_nome} | Preço: R$ {p5_preco:.2f} | Estoque: {p5_estoque} unid.')
                print(f'Validade: {p5_validade} | Descrição: {p5_descricao}')
                print('-' * 30)      

    # 3. EXCLUIR PRODUTO (Expandido para 5 vagas)
    elif opcao == '3':
        print('\nOpção 3 selecionada: Excluindo Produto\n')
        if p1_nome == "" and p2_nome == "" and p3_nome == "" and p4_nome == "" and p5_nome == "":
            print('Não há produtos para excluir.')
        else:
            produto_excluir = input('Digite o nome do produto que deseja excluir: ')
            
            if produto_excluir.lower() == p1_nome.lower() and p1_nome != "":
                p1_nome = p1_descricao = p1_validade = ''  
                p1_estoque = 0
                p1_preco = 0.0
                print('✔️ Produto da vaga 1 excluído com sucesso!')
            elif produto_excluir.lower() == p2_nome.lower() and p2_nome != "":
                p2_nome = p2_descricao = p2_validade = ''  
                p2_estoque = 0
                p2_preco = 0.0
                print('✔️ Produto da vaga 2 excluído com sucesso!')
            elif produto_excluir.lower() == p3_nome.lower() and p3_nome != "":
                p3_nome = p3_descricao = p3_validade = ''  
                p3_estoque = 0
                p3_preco = 0.0
                print('✔️ Produto da vaga 3 excluído com sucesso!')
            elif produto_excluir.lower() == p4_nome.lower() and p4_nome != "":
                p4_nome = p4_descricao = p4_validade = ''  
                p4_estoque = 0
                p4_preco = 0.0
                print('✔️ Produto da vaga 4 excluído com sucesso!')
            elif produto_excluir.lower() == p5_nome.lower() and p5_nome != "":
                p5_nome = p5_descricao = p5_validade = ''  
                p5_estoque = 0
                p5_preco = 0.0
                print('✔️ Produto da vaga 5 excluído com sucesso!')
            else:
                print('❌ Produto não encontrado.')

    # 4. PESQUISAR PRODUTO (Expandido para 5 vagas)
    elif opcao == '4':
        print('\nOpção 4 selecionada: Pesquisando produto...')
        
        if p1_nome == "" and p2_nome == "" and p3_nome == "" and p4_nome == "" and p5_nome == "":
            print('O estoque está completamente vazio.')
        else:
            procurar_produto_no_estoque = input('Digite o nome do produto para procurar no estoque: ')
            
            if procurar_produto_no_estoque.lower() == p1_nome.lower() and p1_nome != "":
                print(f'\n🔍 Produto encontrado na Vaga 1!')
                print(f'Nome: {p1_nome} | Preço: R$ {p1_preco:.2f} | Estoque: {p1_estoque} unidades.')
            elif procurar_produto_no_estoque.lower() == p2_nome.lower() and p2_nome != "":
                print(f'\n🔍 Produto encontrado na Vaga 2!')
                print(f'Nome: {p2_nome} | Preço: R$ {p2_preco:.2f} | Estoque: {p2_estoque} unidades.')
            elif procurar_produto_no_estoque.lower() == p3_nome.lower() and p3_nome != "":
                print(f'\n🔍 Produto encontrado na Vaga 3!')
                print(f'Nome: {p3_nome} | Preço: R$ {p3_preco:.2f} | Estoque: {p3_estoque} unidades.')
            elif procurar_produto_no_estoque.lower() == p4_nome.lower() and p4_nome != "":
                print(f'\n🔍 Produto encontrado na Vaga 4!')
                print(f'Nome: {p4_nome} | Preço: R$ {p4_preco:.2f} | Estoque: {p4_estoque} unidades.')
            elif procurar_produto_no_estoque.lower() == p5_nome.lower() and p5_nome != "":
                print(f'\n🔍 Produto encontrado na Vaga 5!')
                print(f'Nome: {p5_nome} | Preço: R$ {p5_preco:.2f} | Estoque: {p5_estoque} unidades.')
            else:
                print('❌ Esse produto não foi encontrado no estoque.')

    # 5. REALIZAR VENDA (Expandido para 5 vagas + Atualiza a última venda)
    elif opcao == '5':
        print('\nOpção 5 selecionada: Realizando venda...')
        if p1_nome == "" and p2_nome == "" and p3_nome == "" and p4_nome == "" and p5_nome == "":
            print('Não há produtos cadastrados para realizar vendas.')
        else:
            nome_venda = input('Digite o nome do produto que deseja comprar: ')
            
            if nome_venda.lower() == p1_nome.lower() and p1_nome != "":
                qtd_venda = int(input(f"Quantas unidades de {p1_nome} deseja vender? "))
                if qtd_venda <= p1_estoque:
                    p1_estoque -= qtd_venda
                    ultima_venda_valor = qtd_venda * p1_preco
                    print(f'\n✔️ Venda realizada! Total: R$ {ultima_venda_valor:.2f}')
                    print(f'Estoque atual de {p1_nome}: {p1_estoque} unidades.')
                else:
                    print(f'\n❌ Estoque insuficiente! Temos apenas {p1_estoque} unidades em estoque.')

            elif nome_venda.lower() == p2_nome.lower() and p2_nome != "":
                qtd_venda = int(input(f"Quantas unidades de {p2_nome} deseja vender? "))
                if qtd_venda <= p2_estoque:
                    p2_estoque -= qtd_venda
                    ultima_venda_valor = qtd_venda * p2_preco
                    print(f'\n✔️ Venda realizada! Total: R$ {ultima_venda_valor:.2f}')
                    print(f'Estoque atual de {p2_nome}: {p2_estoque} unidades.')
                else:
                    print(f'\n❌ Estoque insuficiente! Temos apenas {p2_estoque} unidades em estoque.')
        
            elif nome_venda.lower() == p3_nome.lower() and p3_nome != "":
                qtd_venda = int(input(f"Quantas unidades de {p3_nome} deseja vender? "))
                if qtd_venda <= p3_estoque:
                    p3_estoque -= qtd_venda
                    ultima_venda_valor = qtd_venda * p3_preco
                    print(f'\n✔️ Venda realizada! Total: R$ {ultima_venda_valor:.2f}')
                    print(f'Estoque atual de {p3_nome}: {p3_estoque} unidades.')
                else:
                    print(f'\n❌ Estoque insuficiente! Temos apenas {p3_estoque} unidades em estoque.')

            elif nome_venda.lower() == p4_nome.lower() and p4_nome != "":
                qtd_venda = int(input(f"Quantas unidades de {p4_nome} deseja vender? "))
                if qtd_venda <= p4_estoque:
                    p4_estoque -= qtd_venda
                    ultima_venda_valor = qtd_venda * p4_preco
                    print(f'\n✔️ Venda realizada! Total: R$ {ultima_venda_valor:.2f}')
                    print(f'Estoque atual de {p4_nome}: {p4_estoque} unidades.')
                else:
                    print(f'\n❌ Estoque insuficiente! Temos apenas {p4_estoque} unidades em estoque.')

            elif nome_venda.lower() == p5_nome.lower() and p5_nome != "":
                qtd_venda = int(input(f"Quantas unidades de {p5_nome} deseja vender? "))
                if qtd_venda <= p5_estoque:
                    p5_estoque -= qtd_venda
                    ultima_venda_valor = qtd_venda * p5_preco
                    print(f'\n✔️ Venda realizada! Total: R$ {ultima_venda_valor:.2f}')
                    print(f'Estoque atual de {p5_nome}: {p5_estoque} unidades.')
                else:
                    print(f'\n❌ Estoque insuficiente! Temos apenas {p5_estoque} unidades em estoque.')
            else:
                print(f'\n🔥 Produto {nome_venda} não encontrado no estoque!')

    # 6. SUPORTE AO CLIENTE
    elif opcao == '6':
        print('\nOpção 6 selecionada: Suporte ao cliente')
        print('1. Central de ajuda (FAQ)')
        print('2. Chat ao vivo com atendente')
        print('3. Enviar formulário para a equipe')
        
        suporte_opcao = input('Digite a opção de suporte desejada: ')
        
        if suporte_opcao == '1':
            print('\n--- Central de Ajuda ---')
            print('P: Como retiro meu pedido? \nR: Diretamente no balcão informando seu nome.')
            print('P: Quais as formas de pagamento? \nR: Aceitamos Pix, Cartão de Crédito e Débito.')
        elif suporte_opcao == '2':
            print('\n🤖 [Chat] Todos os nossos atendentes estão ocupados no momento. Tente novamente mais tarde!')
        elif suporte_opcao == '3':
            mensagem = input('\nDigite sua dúvida ou sugestão para a equipe: ')
            print('✔️ Sua mensagem foi registrada! Responderemos em breve.')
        else:
            print('❌ Opção de suporte inválida.')

    # 7. CANCELAR VENDA (Expandido para 5 vagas)
    elif opcao == '7':
        print('\nOpção 7 selecionada: Cancelando venda...')
        nome_cancelar = input('Digite o nome do produto cuja a venda será cancelada: ')
        
        if nome_cancelar.lower() == p1_nome.lower() and p1_nome != "":
            qtd_cancelar = int(input('Quantidade a ser devolvida ao estoque: '))
            p1_estoque += qtd_cancelar
            print(f'✔️ Venda cancelada. {qtd_cancelar} unidades retornaram ao estoque do {p1_nome}.')
        elif nome_cancelar.lower() == p2_nome.lower() and p2_nome != "":
            qtd_cancelar = int(input('Quantidade a ser devolvida ao estoque: '))
            p2_estoque += qtd_cancelar
            print(f'✔️ Venda cancelada. {qtd_cancelar} unidades retornaram ao estoque do {p2_nome}.')
        elif nome_cancelar.lower() == p3_nome.lower() and p3_nome != "":
            qtd_cancelar = int(input('Quantidade a ser devolvida ao estoque: '))
            p3_estoque += qtd_cancelar
            print(f'✔️ Venda cancelada. {qtd_cancelar} unidades retornaram ao estoque do {p3_nome}.')
        elif nome_cancelar.lower() == p4_nome.lower() and p4_nome != "":
            qtd_cancelar = int(input('Quantidade a ser devolvida ao estoque: '))
            p4_estoque += qtd_cancelar
            print(f'✔️ Venda cancelada. {qtd_cancelar} unidades retornaram ao estoque do {p4_nome}.')
        elif nome_cancelar.lower() == p5_nome.lower() and p5_nome != "":
            qtd_cancelar = int(input('Quantidade a ser devolvida ao estoque: '))
            p5_estoque += qtd_cancelar
            print(f'✔️ Venda cancelada. {qtd_cancelar} unidades retornaram ao estoque do {p5_nome}.')
        else:
            print('❌ Produto não identificado para cancelamento.')

    # 8. RELATÓRIO TÉCNICO / RESUMO DO CAIXA
    elif opcao == '8':
        print('\nOpção 8 selecionada: Relatório Técnico / Resumo do Caixa')
        total_itens = 0
        for estoque in [p1_estoque, p2_estoque, p3_estoque, p4_estoque, p5_estoque]:
            if type(estoque) == int:
                total_itens += estoque
        print(f'\n📦 Total de produtos em estoque geral: {total_itens} unidades.')
        print(f'💰 Última movimentação financeira registrada: R$ {ultima_venda_valor:.2f}')

    # 9. INFORMAÇÕES DO DESENVOLVEDOR
    elif opcao == '9':
        print('\nOpção 9 selecionada: Informações do Desenvolvedor')
        print('\n========================================')
        print('💻 Sistema de Controle de Padaria v1.0')
        print('Desenvolvido como projeto pessoal prático.')
        print('Organização do armazenamento: Memória Estática de Vagas.')
        print('========================================')

    # 0. SAIR
    elif opcao == '0':
        print('Saindo do sistema... Até logo!')
        break

    # OPÇÃO INVÁLIDA
    else:
        print('Opção inválida!')