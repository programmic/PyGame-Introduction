import sys

imageNotFound: str = (
    "\033[1;31mFEHLER:\033[22;39m"
    "Kein Bild\033[3;37m bild.png \033[0;0m im Projektordner.")

pygameNotFound: str = (
    "\033[1;31mFEHLER:\033[22;39m Pygame not installed.\n"
    "Run \033]8;;pip install pygame\033\\pip install pygame\033]8;;\033\\ "
    "in your console to install pygame.\033[0m"
)

unexpectedError: str = "\033[1;31mFEHLER:\033[22;39m Unerwarteter Fehler:"