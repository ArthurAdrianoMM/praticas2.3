import unittest
from app.app import app

class AppTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_print_health_check(self):
        response = self.app.get('/health-check')
        self.assertEqual(200, response.status_code, "Erro no test_http_code!")
        self.assertEqual("<h1>Hello, I'm Alive!</h1>", response.get_data(as_text=True)
                          , "Erro no test_print_health_check!")

    def test_print_hello_success(self):
        # Importa o app para poder testar a rota
        from app.app import app
        tester = app.test_client(self)
        
        # Simula uma requisição GET passando o parâmetro 'name'
        response = tester.get('/hello?name=Estudante')
        
        # Verifica se a requisição deu certo (Status 200 OK)
        self.assertEqual(response.status_code, 200)
        
        # Verifica se o texto retornado é exatamente o esperado
        self.assertEqual(response.data.decode('utf-8'), "Hello, Estudante!")
    
    def test_print_hello_error(self):
        # Importa o app para poder testar a rota
        from app.app import app
        tester = app.test_client(self)
        
        # Simula uma requisição GET SEM o parâmetro 'name'
        response = tester.get('/hello')
        
        # Verifica se o sistema barrou corretamente (Status 400 Bad Request)
        self.assertEqual(response.status_code, 400)
        
        # Verifica se a mensagem de erro retornada é a esperada
        self.assertEqual(response.data.decode('utf-8'), "Nome não informado")