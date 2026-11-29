"""0.8.4 (audit du 29/11/2026) : un lot d'écritures raté ne laisse rien derrière lui.

Avant 0.8.4, `Base.plusieurs` faisait `executemany` puis `commit` sans retour arrière : si une ligne du lot
échouait, les lignes d'avant restaient dans une transaction ouverte et la prochaine écriture les validait
(même défaut que Transhumance avant 0.10.2). Pour Scriptorium : des numéros de page à moitié réécrits."""
from __future__ import annotations

import sqlite3

import pytest

from app.base import Base


def _base(tmp_path):
    b = Base(tmp_path)
    b.ecrire("CREATE TABLE essai (id INTEGER PRIMARY KEY, v TEXT NOT NULL)")
    return b


def test_lot_rate_ne_laisse_aucune_ligne(tmp_path):
    b = _base(tmp_path)
    with pytest.raises(sqlite3.IntegrityError):
        b.plusieurs("INSERT INTO essai (id, v) VALUES (?, ?)", [(1, "a"), (2, "b"), (3, None)])
    assert not b._cnx.in_transaction
    b.ecrire("CREATE TABLE autre (x)")          # l'écriture suivante ne doit rien valider du lot raté
    assert b.lire("SELECT count(*) AS n FROM essai")[0]["n"] == 0


def test_lot_reussi_est_ecrit(tmp_path):
    b = _base(tmp_path)
    b.plusieurs("INSERT INTO essai (id, v) VALUES (?, ?)", [(1, "a"), (2, "b")])
    assert b.lire("SELECT count(*) AS n FROM essai")[0]["n"] == 2


def test_lot_rate_puis_lot_reussi(tmp_path):
    b = _base(tmp_path)
    with pytest.raises(sqlite3.IntegrityError):
        b.plusieurs("INSERT INTO essai (id, v) VALUES (?, ?)", [(1, "a"), (2, None)])
    b.plusieurs("INSERT INTO essai (id, v) VALUES (?, ?)", [(5, "e")])
    assert [l["id"] for l in b.lire("SELECT id FROM essai ORDER BY id")] == [5]
