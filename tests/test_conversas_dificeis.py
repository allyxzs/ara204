import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from conversas_dificeis.core import (  # noqa: E402
    ENTRADA_DEMO, demo_texto, grafico_svg, mascarar, planejar,
)
from conversas_dificeis.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_demo_roteiro_completo(self):
        plano = planejar(ENTRADA_DEMO)
        self.assertEqual(len(plano["etapas"]), 6)
        self.assertEqual(plano["etapas"][0]["titulo"], "Abertura segura")
        self.assertIn("Rafael", plano["etapas"][0]["fala"])
        self.assertIn("eu me sinto sobrecarregado", plano["etapas"][2]["fala"])
        # tensão desce até o acordo
        self.assertLess(plano["etapas"][-1]["tensao"], plano["etapas"][2]["tensao"])

    def test_absolutos_e_rotulos_aumentam_tensao(self):
        calmo = planejar({"tema": "prazos", "relacao": "colega",
                          "fatos": ["atrasou na quinta"], "pedido": "combinar novo prazo"})
        duro = planejar({"tema": "prazos", "relacao": "colega",
                         "fatos": ["você sempre atrasa, nunca entrega, é um preguiçoso"],
                         "pedido": "se não mudar, acabou"})
        self.assertGreater(duro["tensao"], calmo["tensao"])
        self.assertTrue(any("absolutos" in r for r in duro["riscos"]))
        self.assertTrue(any("rótulos" in r for r in duro["riscos"]))

    def test_sem_fatos_nem_pedido_avisa(self):
        plano = planejar({"tema": "algo", "relacao": "amigo"})
        self.assertTrue(any("fato" in r for r in plano["riscos"]))
        self.assertTrue(any("pedido" in r for r in plano["riscos"]))
        self.assertEqual(len(plano["etapas"]), 6)  # roteiro sai mesmo assim

    def test_relacao_influencia_base(self):
        chefia = planejar({"tema": "x", "relacao": "chefia", "fatos": ["f"], "pedido": "p"})
        amigo = planejar({"tema": "x", "relacao": "amigo", "fatos": ["f"], "pedido": "p"})
        self.assertGreater(chefia["tensao"], amigo["tensao"])

    def test_mascaramento(self):
        texto, n = mascarar("senha: abc123 e sk-1234567890abcdef")
        self.assertEqual(n, 2)
        self.assertNotIn("abc123", texto)
        plano = planejar({"tema": "acesso", "fatos": ["a senha: segredo123 vazou"]})
        self.assertEqual(plano["segredos_mascarados"], 1)
        self.assertNotIn("segredo123", json.dumps(plano, ensure_ascii=False))

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(demo_texto(), demo_texto())
        self.assertIn("ARA 204", demo_texto())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertTrue(grafico_svg().startswith("<svg"))


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara204", "porta": 2040})

    def test_demo_api(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(len(json.loads(corpo)["etapas"]), 6)

    def test_post_planejar(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/planejar",
            data=json.dumps({"tema": "barulho", "relacao": "vizinho",
                             "fatos": ["música alta às 2h"], "pedido": "baixar após as 22h"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            plano = json.loads(r.read())
        self.assertIn("barulho", plano["etapas"][0]["fala"])

    def test_post_json_ruim(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/planejar",
            data=b"{quebrado", headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)

    def test_pagina_roxa_com_termometro(self):
        _, html = self._get("/")
        self.assertIn("Conversas Difíceis", html)
        self.assertIn("termometro", html)
        self.assertIn("etapas", html)


if __name__ == "__main__":
    unittest.main()
