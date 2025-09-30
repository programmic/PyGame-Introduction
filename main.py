import ErrorCodes as ErrorCode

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


def main():
    # Beispiel: Bild laden
    try:
        image: pg.image = pg.image.load("./bild.png").convert_alpha()
        #                         PNGs mit Alphawert laden -^ 
    except FileNotFoundError:   print(ErrorCode.imageNotFound)      ; exit(1)
    except Exception as e:      print(ErrorCode.unexpectedError, e) ; exit(1)

    
    image = pg.transform.scale
    (
        image,
        (
            image.get_width() // 2,
            image.get_height() // 2
        )
    )  # Bild skalieren

    image_rect: pg.rect = image.get_rect(
        center = (
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT / 2
        )
    )  # Bild initialisieren

    # Escape hook
    running: bool = True
    while running:
        for event in pg.event.get():
            # Event handeling: 
            # Jeder Input (Tastatur, Maus, Fensterinteraktionen (Fenster bewegen, skalieren etc.)) werden hier abgefragt.
            if event.type == pg.QUIT: running = False # Rotes X wird gedrückt
            if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE: running = False
        mouse_x, mouse_y = pg.mouse.get_pos() # Speichert die aktuelle Mausposition

        # Bild zu Maus bewegen
        image_rect.center = (mouse_x, mouse_y)


        # Bildschirm mit Hintergrundfarbe überschreiben.
        # Witzig wenn vergessen ;)
        screen.fill(WHITE) 

        # Gegenstände auf den Bildschirm zeichen
        screen.blit(image, image_rect.topleft)

        # Bildschirm updaten (Alles was seit dem letzten Update gezeichnet wurde wird jetzt angezeigt)
        pg.display.flip()

        # Framerate festsetzen: Wichtig für Performance
        # Ohne diese Zeile läuft das Spiel so schnell wie der Computer es schafft.
        # Dadurch werden erstens die CPU und GPU unnötig belastet
        # und zweitens läuft das Spiel auf jedem Computer unterschiedlich schnell.
        clock.tick(FPS)

    pg.quit()
    exit(1)

# Stellt sicher, dass die main()-Funktion nur ausgeführt wird, 
# wenn das Skript direkt ausgeführt wird und nicht,
# wenn es als Modul in einem anderen Skript importiert wird.
# Hier überflüssig, aber generell gute Angewohnheit
if __name__ == "__main__":
    main()