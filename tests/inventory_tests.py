import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import database
from inventory import (
    initialize_database, add_product, modify_product, remove_product,
    list_products, find_product, calculate_inventory_summary, determine_status
)


class TestDetermineStatus(unittest.TestCase):
    def test_agotado(self):
        self.assertEqual(determine_status(0), "Agotado")

    def test_stock_bajo(self):
        self.assertEqual(determine_status(3), "Stock bajo")

    def test_stock_bajo_limite(self):
        self.assertEqual(determine_status(5), "Stock bajo")

    def test_disponible(self):
        self.assertEqual(determine_status(10), "Disponible")


class TestAddProduct(unittest.TestCase):
    def setUp(self):
        self.test_db = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.test_db.close()
        database.DB_NAME = self.test_db.name
        initialize_database()

    def tearDown(self):
        os.unlink(self.test_db.name)

    def test_registro_exitoso(self):
        ok, msg = add_product({
            "id": 1, "nombre": "Laptop", "categoria": "Tecnologia",
            "cantidad": 10, "precio": 999.99
        })
        self.assertTrue(ok)
        self.assertIn("exitosamente", msg)

    def test_id_duplicado(self):
        add_product({
            "id": 1, "nombre": "Laptop", "categoria": "Tecnologia",
            "cantidad": 10, "precio": 999.99
        })
        ok, msg = add_product({
            "id": 1, "nombre": "Mouse", "categoria": "Tecnologia",
            "cantidad": 5, "precio": 25.0
        })
        self.assertFalse(ok)
        self.assertIn("Ya existe", msg)

    def test_nombre_vacio(self):
        ok, msg = add_product({
            "id": 2, "nombre": "", "categoria": "Tecnologia",
            "cantidad": 5, "precio": 25.0
        })
        self.assertFalse(ok)
        self.assertIn("nombre", msg.lower())

    def test_categoria_vacia(self):
        ok, msg = add_product({
            "id": 3, "nombre": "Teclado", "categoria": "",
            "cantidad": 5, "precio": 25.0
        })
        self.assertFalse(ok)
        self.assertIn("categoria", msg.lower())

    def test_cantidad_negativa(self):
        ok, msg = add_product({
            "id": 4, "nombre": "Mouse", "categoria": "Tecnologia",
            "cantidad": -1, "precio": 25.0
        })
        self.assertFalse(ok)
        self.assertIn("cantidad", msg.lower())

    def test_precio_negativo(self):
        ok, msg = add_product({
            "id": 5, "nombre": "Mouse", "categoria": "Tecnologia",
            "cantidad": 5, "precio": -10
        })
        self.assertFalse(ok)
        self.assertIn("precio", msg.lower())

    def test_precio_no_numerico(self):
        ok, msg = add_product({
            "id": 6, "nombre": "Mouse", "categoria": "Tecnologia",
            "cantidad": 5, "precio": "abc"
        })
        self.assertFalse(ok)
        self.assertIn("precio", msg.lower())

    def test_id_no_numerico(self):
        ok, msg = add_product({
            "id": "abc", "nombre": "Mouse", "categoria": "Tecnologia",
            "cantidad": 5, "precio": 25.0
        })
        self.assertFalse(ok)
        self.assertIn("ID", msg)


class TestModifyProduct(unittest.TestCase):
    def setUp(self):
        self.test_db = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.test_db.close()
        database.DB_NAME = self.test_db.name
        initialize_database()
        add_product({
            "id": 1, "nombre": "Laptop", "categoria": "Tecnologia",
            "cantidad": 10, "precio": 999.99
        })

    def tearDown(self):
        os.unlink(self.test_db.name)

    def test_modificar_exitoso(self):
        ok, msg = modify_product({
            "id": 1, "nombre": "Laptop Pro", "categoria": "Tecnologia",
            "cantidad": 3, "precio": 1299.99
        })
        self.assertTrue(ok)
        p = find_product(1)
        self.assertEqual(p["nombre"], "Laptop Pro")
        self.assertEqual(p["cantidad"], 3)

    def test_producto_no_existe(self):
        ok, msg = modify_product({
            "id": 999, "nombre": "No existe", "categoria": "Test",
            "cantidad": 1, "precio": 10
        })
        self.assertFalse(ok)
        self.assertIn("No se encontro", msg)


class TestRemoveProduct(unittest.TestCase):
    def setUp(self):
        self.test_db = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.test_db.close()
        database.DB_NAME = self.test_db.name
        initialize_database()
        add_product({
            "id": 1, "nombre": "Laptop", "categoria": "Tecnologia",
            "cantidad": 10, "precio": 999.99
        })

    def tearDown(self):
        os.unlink(self.test_db.name)

    def test_eliminar_exitoso(self):
        ok, msg = remove_product(1)
        self.assertTrue(ok)
        self.assertIsNone(find_product(1))

    def test_eliminar_no_existe(self):
        ok, msg = remove_product(999)
        self.assertFalse(ok)


class TestInventorySummary(unittest.TestCase):
    def setUp(self):
        self.test_db = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        self.test_db.close()
        database.DB_NAME = self.test_db.name
        initialize_database()

    def tearDown(self):
        os.unlink(self.test_db.name)

    def test_resumen_vacio(self):
        products = list_products()
        s = calculate_inventory_summary(products)
        self.assertEqual(s["total_productos"], 0)
        self.assertEqual(s["total_unidades"], 0)
        self.assertEqual(s["valor_total"], 0)

    def test_resumen_con_productos(self):
        add_product({
            "id": 1, "nombre": "Laptop", "categoria": "Tech",
            "cantidad": 10, "precio": 100.0
        })
        add_product({
            "id": 2, "nombre": "Mouse", "categoria": "Tech",
            "cantidad": 3, "precio": 25.0
        })
        add_product({
            "id": 3, "nombre": "Agotado", "categoria": "Tech",
            "cantidad": 0, "precio": 50.0
        })

        products = list_products()
        s = calculate_inventory_summary(products)

        self.assertEqual(s["total_productos"], 3)
        self.assertEqual(s["total_unidades"], 13)
        self.assertEqual(s["valor_total"], round(10 * 100 + 3 * 25 + 0 * 50, 2))
        self.assertEqual(s["stock_bajo"], 1)
        self.assertEqual(s["agotados"], 1)


if __name__ == "__main__":
    unittest.main()
