"""ë-C3 Aircross videosunun sahne düzeni: ë-C3 filminin (ec3film.py) bu gövdenin ölçülerine taşınmışı"""
from . import ec3film
from .aircross import DY, DZ, KY

OLCU = {
    **ec3film.OLCU, "on": (DY, DZ), "kabin": (KY, KY), "mentese": (0, 1.130, 1.010), "teker": (.340, 1.335), "bariyer": .125, "uzak": 1.07,
    "far": (.675, .92, 1.99), "tepe": 1.69, "igne": {"emotor": (-.10, 1.06, 1.70), "secici": (.30, 1.36, .40), "aku": (.38, 1.10, 1.32)},
}


def kur(veri, bilgi):
    return ec3film.kur(veri, bilgi, OLCU)
