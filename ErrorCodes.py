import sys

imageNotFound: str = (
    "FEHLER: Kein Bild 'bild.png' im Projektordner."
)

pygameNotFound: str = (
    "FEHLER: Pygame nicht installiert.\n"
    "Installiere mit: python -m pip install pygame"
)

unexpectedError: str = (
    "FEHLER: Unerwarteter Fehler.\n"
    "Bitte melde dies dem Entwickler.\n"
    "Fehlermeldung: "
)

imageUseReplacementWarning: str = (
    "WARNUNG: Kein Bild gefunden. Magenta Platzhalterbild wird verwendet."
)