"""Tests rapides du projet : python -m pytest (depuis le dossier du projet)."""
import sys
from pathlib import Path

# Rend les modules du projet importables depuis le dossier tests/.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from neurone import (compter_droites, compter_fonctions_lineaires,  # noqa: E402
                     diagnostiquer_separabilite, entrainer_perceptron,
                     marche, relu, seuil)
from portes import charger_portes, table_dict, table_liste  # noqa: E402


def test_activations():
    assert seuil(0) == 1 and marche(0) == 0
    assert relu(-3) == 0 and relu(2) == 2


def test_csv_charge_les_quatre_portes():
    portes = charger_portes()
    assert list(portes) == ["ET", "OU", "NON-ET", "XOR"]
    assert portes["XOR"] == [0, 1, 1, 0]


def test_perceptron_apprend_et():
    res = entrainer_perceptron(table_liste([0, 0, 0, 1]))
    assert res["appris"]
    assert res["poids"] == [2, 1] and res["biais"] == -2


def test_perceptron_echoue_sur_xor():
    res = entrainer_perceptron(table_liste([0, 1, 1, 0]))
    assert not res["appris"]


def test_xor_detecte_par_la_boucle():
    d = diagnostiquer_separabilite(table_liste([0, 1, 1, 0]))
    assert d["verdict"] == "non séparable"


def test_aucune_droite_pour_le_xor():
    crans = [k / 2 for k in range(-4, 5)]
    assert compter_droites(table_dict([0, 1, 1, 0]), crans) == 0
    assert compter_droites(table_dict([0, 0, 0, 1]), crans) == 20


def test_quatorze_fonctions_sur_seize():
    assert compter_fonctions_lineaires(2, 2) == (14, 16)
