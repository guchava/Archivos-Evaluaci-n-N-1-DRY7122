import requests
import unittest

def get_device_data(device_id):
    """
    Simula la obtención de información de un dispositivo de red SDN
    consumiendo una API pública.
    """
    url = f"https://jsonplaceholder.typicode.com/users/{device_id}"
    try:
        response = requests.get(url)
        response.raise_for_status() 
        return response.json()      
    except requests.exceptions.RequestException as e:
        print(f"Error al conectar con la API: {e}")
        return None

class TestSDNControllerMonitor(unittest.TestCase):
    
    def setUp(self):
        """
        Método de preparación. Se ejecuta antes de cada prueba.
        Obtenemos los datos del dispositivo con ID 1 para usarlos en los tests.
        """
        self.device_id = 1
        self.device_data = get_device_data(self.device_id)

    def test_validacion_tipo_dato(self):
        """
        Prueba 1: Comprobar que la función devuelva un diccionario 
        (objeto JSON analizado) y no una lista o cadena simple.
        """
        self.assertIsInstance(
            self.device_data, 
            dict, 
            "Error: Los datos recibidos no son un diccionario."
        )

    def test_validacion_integridad_atributos(self):
        """
        Prueba 2: Verificar que el objeto contenga claves esenciales 
        para la gestión SDN ('id' y 'username').
        """
        
        self.assertIsNotNone(self.device_data, "Error: No se obtuvieron datos de la API.")
        
        self.assertIn('id', self.device_data, "Error: Falta el atributo esencial 'id'.")
        self.assertIn('username', self.device_data, "Error: Falta el atributo esencial 'username'.")

    def test_validacion_valor_esperado(self):
        """
        Prueba 3: Confirmar que, para el ID 1, el valor de un campo 
        coincida con el registro maestro. 
        En JSONPlaceholder, el ID 1 tiene el username 'Bret'.
        """
        valor_esperado = "Bret"
        valor_obtenido = self.device_data.get('username')
        
        self.assertEqual(
            valor_obtenido, 
            valor_esperado, 
            f"Error: El username esperado era '{valor_esperado}', pero se obtuvo '{valor_obtenido}'."
        )

if __name__ == '__main__':
     unittest.main(verbosity=2)
