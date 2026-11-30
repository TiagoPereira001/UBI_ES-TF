"""Com DEBUG desligado o servidor não arranca com a chave que está no GitHub."""

import os
import subprocess
import sys

from django.conf import settings
from django.test import SimpleTestCase


def arrancar(**ambiente):
    base = {k: v for k, v in os.environ.items() if k not in ("DJANGO_SECRET_KEY", "DJANGO_DEBUG")}
    return subprocess.run(
        [sys.executable, "manage.py", "check"], cwd=settings.BASE_DIR, env={**base, **ambiente}, capture_output=True
    )


class Producao(SimpleTestCase):
    def test_recusa_a_chave_de_desenvolvimento(self):
        resultado = arrancar(DJANGO_DEBUG="0")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn(b"DJANGO_SECRET_KEY", resultado.stderr)

    def test_arranca_com_uma_chave_propria(self):
        resultado = arrancar(DJANGO_DEBUG="0", DJANGO_SECRET_KEY="uma-chave-propria-com-bastantes-letras")
        self.assertEqual(resultado.returncode, 0)
