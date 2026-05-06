import unittest

from prova_viva.validador import gerar_markdown, validar


class ValidadorTest(unittest.TestCase):
    def test_falha_quando_campo_obrigatorio_nao_vem(self):
        resultado = validar("criar chamado", {"status": 201, "campos_obrigatorios": ["id"]}, {"status": 201, "body": {}})

        self.assertFalse(resultado.ok)
        self.assertIn("campo ausente", resultado.detalhes[0])

    def test_relatorio_marca_ok(self):
        resultado = validar("status", {"status": 200}, {"status": 200, "body": {}})

        self.assertIn("OK", gerar_markdown([resultado]))


if __name__ == "__main__":
    unittest.main()
