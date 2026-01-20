# test_contactos.py
import unittest
import Contactos  # archivo Contactos.py

class TestContactos(unittest.TestCase):
    def setUp(self):
        """Limpia la lista antes de cada prueba."""
        Contactos.contactos = []

    def test_crear_contacto_guarda_datos(self):
        """Verifica que Contacto guarde bien sus atributos."""
        c = Contactos.Contacto("Ana", "123456", "ana@test.com", "Calle 1")
        self.assertEqual(c.nombre, "Ana")
        self.assertEqual(c.telefono, "123456")
        self.assertEqual(c.correo, "ana@test.com")
        self.assertEqual(c.direccion, "Calle 1")

    def test_agregar_contacto_objeto(self):
        """Verifica que agregar_contacto_objeto funcione."""
        c = Contactos.Contacto("Juan", "999", "juan@test.com", "Calle 2")
        Contactos.agregar_contacto_objeto(c)
        self.assertEqual(len(Contactos.contactos), 1)
        self.assertEqual(Contactos.contactos[0].nombre, "Juan")

    def test_buscar_contactos_por_nombre(self):
        """Verifica busqueda parcial de nombres."""
        c1 = Contactos.Contacto("Laura", "111", "l@test.com", "Dir 1")
        c2 = Contactos.Contacto("Pedro", "222", "p@test.com", "Dir 2")
        Contactos.agregar_contacto_objeto(c1)
        Contactos.agregar_contacto_objeto(c2)
        
        resultado = Contactos.buscar_contactos_por_nombre("lau")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].nombre, "Laura")

if __name__ == "__main__":
    unittest.main()

