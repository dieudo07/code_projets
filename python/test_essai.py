import os
import tempfile
import unittest

import essai


class TestEssai(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.orig_stock_file = essai.STOCK_FILE
        self.orig_tmp_file = essai.TMP_STOCK_FILE
        essai.STOCK_FILE = os.path.join(self.temp_dir.name, "stock_pharmacie.txt")
        essai.TMP_STOCK_FILE = os.path.join(self.temp_dir.name, "stock_pharmacie.tmp")

    def tearDown(self):
        essai.STOCK_FILE = self.orig_stock_file
        essai.TMP_STOCK_FILE = self.orig_tmp_file
        self.temp_dir.cleanup()

    def test_initial_load_creates_file(self):
        self.assertFalse(os.path.exists(essai.STOCK_FILE))
        stock = essai.charger_stock()
        self.assertTrue(os.path.exists(essai.STOCK_FILE))
        self.assertEqual(stock[0]["id"], 101)
        self.assertEqual(stock[0]["nom"], "Paracetamol")

    def test_save_and_reload(self):
        stock = essai.initialiser_stock()
        stock[0]["quantite"] = 45
        essai.sauvegarder_stock(stock)
        loaded = essai.charger_stock()
        self.assertEqual(loaded[0]["quantite"], 45)

    def test_search_by_id_or_name(self):
        stock = essai.initialiser_stock()
        result_by_id = essai.chercher_medicament_lineaire(stock, "101")
        result_by_name = essai.chercher_medicament_lineaire(stock, "Paracetamol")
        self.assertIsNotNone(result_by_id)
        self.assertIsNotNone(result_by_name)
        self.assertEqual(result_by_id["nom"], "Paracetamol")
        self.assertEqual(result_by_name["id"], 101)

    def test_sell_updates_stock(self):
        stock = essai.initialiser_stock()
        essai.sauvegarder_stock(stock)
        essai.vendre_medicament(stock, "Paracetamol", 5)
        self.assertEqual(stock[0]["quantite"], 45)
        reloaded = essai.charger_stock()
        self.assertEqual(reloaded[0]["quantite"], 45)

    def test_load_ignores_invalid_lines(self):
        with open(essai.STOCK_FILE, "w", encoding="utf-8") as f:
            f.write("bad;line\n")
            f.write("101;Paracetamol;50;500\n")
        loaded = essai.charger_stock()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["id"], 101)


if __name__ == "__main__":
    unittest.main()
