import importlib.util
import pathlib
import unittest

MODULO_PATH = pathlib.Path(__file__).resolve().parent.parent / "exercicios" / "01_lista_compras.py"
SPEC = importlib.util.spec_from_file_location("lista_compras", MODULO_PATH)
MODULO = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULO)


class TestListaCompras(unittest.TestCase):
    def test_adiciona_item_valido(self) -> None:
        itens = ["Arroz"]
        resultado = MODULO.adicionar_item(itens, "  Leite  ")
        self.assertEqual(resultado, ["Arroz", "Leite"])

    def test_ignora_item_vazio(self) -> None:
        itens = ["Arroz"]
        resultado = MODULO.adicionar_item(itens, "   ")
        self.assertEqual(resultado, ["Arroz"])


if __name__ == "__main__":
    unittest.main()
