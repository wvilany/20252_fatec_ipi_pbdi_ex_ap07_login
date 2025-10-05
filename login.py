'''Adicione a opção número 3 ao menu. Ela deve permitir que o usuário faça a inserção de
novos usuários na base gerenciada pelo PostgreSQL.
Veja uma possível solução no Bloco de Código 1.
Bloco de Código 1'''

import psycopg
print (psycopg)

class Usuario:
    def __init__(self, login, senha):
        self.login = login
        self.senha = senha

#definição do método: ele recebe um objeto do tipo Usuario
def existe (usuario):
    #Abre a conexão
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="20221_pessoal_db_login",
        user="postgres",
        password="postgres"
    ) as conexao:
        #obtém um cursor
        with conexao.cursor() as cursor:
            #executa o comando
            cursor.execute('SELECT * FROM tb_usuario WHERE login=%s AND senha=%s', (f'{usuario.login}', f'{usuario.senha}'))
            #obtém o resultado
            result = cursor.fetchone()
            #verifica se o resultado é diferente de None, o que indica que o
            #usuário existe na base
            return result != None



'''
EXEMPLO
#método que insere usuário na base
def inserir (usuario):
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="20221_pessoal_db_login",
        user="postgres",
        password="postgres"
    ) as conexao:
        with conexao.cursor() as cursor:
            cursor.execute ('INSERT INTO tb_usuario (login, senha) VALUES (%s, %s)', (f'{usuario.login}', f'{usuario.senha}'))
            return cursor.rowcount >= 1'''

def inserir_usuario(usuario):
    # conecta ao banco
    conexao = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="20221_pessoal_db_login",
        user="postgres",
        password="postgres"
    )
    
    cursor = conexao.cursor()
    
    # insere usuário
    cursor.execute("INSERT INTO tb_usuario (login, senha) VALUES (%s, %s)", (usuario.login, usuario.senha))
    
    # confirma a inserção
    conexao.commit()
    
    # fecha conexão
    cursor.close()
    conexao.close()
    
    # retorna True se conseguiu inserir
    return True

#definição da função
def menu():
    #texto a ser exibido
    texto = "0-Fechar Sistema\n1-Login\n2-Logoff\n3-Cadastrar novo usuário\n"
    #usuário ainda não existe
    usuario = None
    #capturamos a opção do usuário
    op = int (input (texto))
    #enquanto ele não digitar zero
    while op != 0:
    #se digitar 1, capturamos login e senha e verificamos se o usuário existe na base
        if op == 1:
            login = input ("Digite seu login\n")
            senha = input ("Digite sua senha\n")
            usuario = Usuario (login, senha)
            print ("Usuário OK!!!" if existe(usuario) else "Usuário NOK!!!")
        #se ele digitar 2, configuramos o usuario como "None" novamente
        elif op == 2:
            usuario = None
            print ("Logoff realizado com sucesso")
            

        #   EXEMPLO
        #elif op == 3:
        #login = input ("Digite login do novo usuário\n")
        #senha = input ("Digite senha do novo usuário\n")
        #novoUsuario = Usuario (login, senha)
        #print ("Inserção OK!!!" if inserir(novoUsuario) else "Inserção NOK")
    

        elif op == 3:
            login = input("Digite o login do novo usuário: ")
            senha = input("Digite a senha do novo usuário: ")
            novo_usuario = Usuario(login, senha)
            
            if inserir_usuario(novo_usuario):
                print("Usuário cadastrado com sucesso!")
            else:
                print("Falha ao cadastrar usuário")

        else:
            print ("Opção inválida")
            op = int (input (texto))
    else:
        #se digitar zero, dizemos adeus. Observe que esse else está associado ao while
        print ("Até mais")

#chamamos a função menu
menu()