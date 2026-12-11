"""Automatiske tester. Kjør med: python -m unittest"""
import unittest

from utstyr import UTSTYR, sok


class TestSok(unittest.TestCase):
    def navn(self, treff):
        return [post["navn"] for post in treff]

    def test_navnetreff_kommer_foer_beskrivelsestreff(self):
        self.assertEqual(self.navn(sok(UTSTYR, "MUS")), ["Trådløs mus", "Tastaturpakke"])

    def test_samme_rekkefolge_med_kategorifilter(self):
        self.assertEqual(
            self.navn(sok(UTSTYR, "mus", "Tilbehør")), ["Trådløs mus", "Tastaturpakke"]
        )

    def test_null_treff_i_kategori_uten_treff(self):
        self.assertEqual(sok(UTSTYR, "mus", "Nettverk"), [])

    def test_store_og_smaa_bokstaver_spiller_ingen_rolle(self):
        self.assertEqual(sok(UTSTYR, "RUTER"), sok(UTSTYR, "ruter"))


if __name__ == "__main__":
    unittest.main()
