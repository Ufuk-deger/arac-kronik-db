"""Blender istemeyen ortak film bilgisi (akis_tema.py de kullanır)"""
import hashlib
import json


def ozet(veri):
    """Film seslendirmeye saniyesiyle bağlıdır; ses değişirse eski kareler kullanılmasın"""
    return hashlib.sha1(json.dumps([veri["toplam"], [[p["tur"], p["bas"], p["son"], p["cumle"]] for p in veri["parcalar"]]]).encode()).hexdigest()[:12]
