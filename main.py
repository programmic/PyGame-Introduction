import ErrorCodes as ErrorCode
from pathlib import Path
import sys

try:
    import pygame as pg
except ModuleNotFoundError:
    print(ErrorCode.pygameNotFound)
    exit(1)

# Initialize Pygame
pg.init()
clock: pg.time.Clock = pg.time.Clock()

# Fenster Titel
pg.display.set_caption("Pygame Project Base")

# Konstante Variablen
SCREEN_WIDTH: int = 800
SCREEN_HEIGHT: int = 600
FPS: int = 60 # Frames per second / Bilder pro Sekunde

# Farben
WHITE: tuple[int, int, int] = (255, 255, 255)
BLACK: tuple[int, int, int] = (  0,   0,   0)

# Stellt das Fenster auf eine Größe von 800x600 pixeln.
# Für Vollbild auf 1920x1080 setzen
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Assets Verzeichnis (use project-relative path)
assets_dir = Path(__file__).parent / "assets"


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pg.time.Clock()
        self.running = True

        # Bild laden mit robustem Fallback
        image_path = assets_dir / "bild.png"

        # Wenn das assets-Verzeichnis oder die Datei nicht existiert, nutze ein Platzhalterbild
        if not image_path.exists():
            print(ErrorCode.imageNotFound)
            self.image = pg.Surface((50, 50), pg.SRCALPHA)
            self.image.fill((255, 0, 255))
            print(ErrorCode.imageUseReplacementWarning)
        else:
            try:
                self.image: pg.Surface = pg.image.load(image_path).convert_alpha()
            except Exception as e:
                # Falls Laden fehlschlägt, trotzdem ein Ersatzbild erzeugen damit das Programm weiterläuft
                print(ErrorCode.unexpectedError, e)
                self.image = pg.Surface((50, 50), pg.SRCALPHA)
                self.image.fill((255, 0, 255))
                print(ErrorCode.imageUseReplacementWarning)

        # Bild skalieren (sichere Ganzzahlgröße, mindestens 1x1)
        new_w = max(1, self.image.get_width() // 2)
        new_h = max(1, self.image.get_height() // 2)
        self.image = pg.transform.scale(self.image, (new_w, new_h))  # Bild skalieren

        self.image_rect: pg.Rect = self.image.get_rect(
            center = (
                SCREEN_WIDTH / 2,
                SCREEN_HEIGHT / 2
            )
        )  # Bild initialisieren

        

    def handle_events(self):
        for event in pg.event.get():
            # Event handeling: 
            # Jeder Input (Tastatur, Maus, Fensterinteraktionen (Fenster bewegen, skalieren etc.)) werden hier abgefragt.
            if event.type == pg.QUIT: self.running = False # Rotes X wird gedrückt
            if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE: self.running = False

    def update(self):
        mouse_x, mouse_y = pg.mouse.get_pos() # Speichert die aktuelle Mausposition

        # Bild zu Maus bewegen
        self.image_rect.center = (mouse_x, mouse_y)

        # Bildschirm mit Hintergrundfarbe überschreiben.
        # Witzig wenn vergessen ;)
        self.screen.fill(WHITE) 

        # Gegenstände auf den Bildschirm zeichen
        self.screen.blit(self.image, self.image_rect.topleft)

    def draw(self):
        # Bildschirm updaten (Alles was seit dem letzten Update gezeichnet wurde wird jetzt angezeigt)
        pg.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            pg.display.flip()
            self.clock.tick(FPS)

        pg.quit()
        exit(1)

# Stellt sicher, dass die main()-Funktion nur ausgeführt wird, 
# wenn das Skript direkt ausgeführt wird und nicht,
# wenn es als Modul in einem anderen Skript importiert wird.
# Hier überflüssig, aber generell gute Angewohnheit
def main():
    pg.init()
    clock = pg.time.Clock()
    pg.display.set_caption("Pygame Project Base")
    screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    game = Game(screen)
    game.run()
    
    pg.quit()
    sys.exit(0)

if __name__ == "__main__":
    main()