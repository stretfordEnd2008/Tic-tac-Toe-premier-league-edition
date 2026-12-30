import pygame
from GUI_menu import game_main_menu
from tttple_credits import CreditsScreen
from game_mode_picker import gm_picker
from main_game_GUI import game_on_GUI
from main_game_GUI_aiez import game_on_GUI_aiez
from main_game_GUI_aihard import game_on_GUI_aihard

class GUIManager:
    def __init__(self, width, height, w_num, grid_size):
        #Konstruktor der GUI initialisieren
        pygame.init()

        #fps-Variable legt 60 FPS durch Methode set_fps() fest, um fluessiges Spielerlebnis zu gewaehrleisten
        #Durch die print()-Methode wird die FPS ueberprueft und auf Menue angezeigt
        self.fps = pygame.time.Clock()

        #Als jeweils Variablen gespeichert, damit man diese auf Wunsch aendern kann
        #Fenstergroesse - Hoehe 1920px und Breite 1080px in __name__ = __init__
        if w_num % 2 != 0:
            self.w = w_num
        else:
            print(".\n.\n.\nERROR: AMOUNT TO WIN IN BEST-OF-MODE MUST BE ODD\n.\n.\n.\n")
            pygame.time.delay(2500)
            raise ValueError()
        
        if width >= 1000:
            self.width = width
        else:
            print(".\n.\n.\nERROR: WINDOW WIDTH MUST BE LARGER THAN 1000\n.\n.\n.\n")
            pygame.time.delay(2500)
            raise ValueError()
            
        if height >= 800:
            self.height = height
        else:
            print(".\n.\n.\nERROR: WINDOW HEIGHT MUST BE LARGER THAN 800\n.\n.\n.\n")
            pygame.time.delay(2500)
            raise ValueError()
        
        if grid_size <= 4:
            self.grid_size = grid_size
        else: 
            print(".\n.\n.\nWARNING: LOGOS CANNOT BE PRINTED PROPERLY ON BOARD LARGER THAN 4x4\n.\n.\n.\n")
            to_continue = input("CONTINUE (Y/N): ")
            if str(to_continue) == "y" or str(to_continue) == "Y":
                self.grid_size = grid_size
            elif str(to_continue) == "n" or str(to_continue) == "N":
                g_grid_size = input("ENTER TIC TAC TOE BOARD SIZE: ")
                game = GUIManager(int(game_width), int(game_height), int(game_best_of), int(g_grid_size))
                game.run()

        #Neues Spiel-Fenster erzeugen und Titel des Fensters
        self.displayCurrent = pygame.display.set_mode((width, height))
        self.displayCur_rect = self.displayCurrent.get_rect()
        pygame.display.set_caption('TIC TAC TOE: Premier League Edition')

        #Kleines Logo des Spielfensters
        self.pl_icon = pygame.image.load('assets/pl_icon.png')

        #Hintergrundfarbe in Premier League-Stil
        self.pl_theme = (44,0,51)

        #Farbe der Buttons
        self.white = (255,255,255)
        self.gray = (105,105,105)
        self.black = (0,0,0)
        self.yellow = (255,255,0)

        #Farbe der Buttons wenn Mauszeiger darueber ist
        self.color_hover = (128,128,128)

        #Schriftarten und -groessen der GUI
        self.font = pygame.font.SysFont('Helvetica', bold=True, size=100)
        self.fontButton = pygame.font.Font('assets/premier-league.ttf', 35)

        #Schriftart und -groesse der FPS-Anzeige
        self.fontFPS = pygame.font.Font('assets/premier-league.ttf', 16)

        #Hintergrundmusik der Premier League
        pygame.mixer.music.load('assets/pl_anthem_2023.wav')

        #Spielt die Hintergrundmusik ab
        #ABER: In der Schleife wird das Abspielen stets durch die while-Schleife vom Anfang abgespielt, 
        #D.h. evtl. kann die Musik gar nicht abgespielt werden 
        #In einer Methode (Bsp. displayBoard()) spielt die Musik nur dann ab, wenn man die Methode displayBoard() aufruft
        #Und zwar vom Anfang an
        pygame.mixer.music.play(-1)  

        #enthaelt das aktuelle Fenster (Menue oder Spiel)
        self.current_screen = None

    def main_menu_screen(self):
        self.current_screen = game_main_menu(self.displayCurrent,
                                             self.width,
                                             self.height,
                                             self.pl_theme,
                                             self.pl_icon,
                                             self.white,
                                             self.gray,
                                             self.black,
                                             self.color_hover,
                                             self.font,
                                             self.fontButton,
                                             self.fontFPS,
                                             self.fps
                                             )
        
    def g_select_screen(self):
        self.current_screen = gm_picker(self.displayCurrent,
                                        self.width,
                                        self.height,
                                        self.w,
                                        self.grid_size,
                                        self.yellow,
                                        self.pl_theme,
                                        self.pl_icon,
                                        self.white,
                                        self.gray,
                                        self.black,
                                        self.color_hover,
                                        self.font,
                                        self.fontButton,
                                        self.fontFPS,
                                        self.fps
                                        )

    def hardai_game_screen(self):
        self.current_screen = game_on_GUI_aihard(self.displayCurrent,
                                          self.width,
                                          self.height,
                                          self.pl_theme,
                                          self.pl_icon,
                                          self.fontFPS,
                                          self.font,
                                          self.fontButton,
                                          self.yellow,
                                          self.white,
                                          self.color_hover
                                          )
        
    def normal_game_screen(self):
        self.current_screen = game_on_GUI(self.displayCurrent,
                                          self.width,
                                          self.height,
                                          self.pl_theme,
                                          self.w,
                                          self.pl_icon,
                                          self.fontFPS,
                                          self.font,
                                          self.fontButton,
                                          self.grid_size,
                                          self.yellow,
                                          self.white,
                                          self.color_hover
                                          )
    
    def ezai_game_screen(self):
        self.current_screen = game_on_GUI_aiez(self.displayCurrent,
                                          self.width,
                                          self.height,
                                          self.pl_theme,
                                          self.pl_icon,
                                          self.fontFPS,
                                          self.font,
                                          self.fontButton,
                                          self.grid_size,
                                          self.yellow,
                                          self.white,
                                          self.color_hover
                                          )
        
    def credits(self):
        self.current_screen = CreditsScreen(self.displayCurrent,
                                            self.width,
                                            self.height,
                                            self.fps
                                            )

    def event_handler(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        next_screen = self.current_screen.update()
        if next_screen == "g_select_screen":
            self.g_select_screen()
            pygame.display.update()
        elif next_screen == "normal_game":
            self.normal_game_screen()
            pygame.display.update()
        elif next_screen == "ezai_game":
            self.ezai_game_screen()
            pygame.display.update()
        elif next_screen == "hardai_game":
            self.hardai_game_screen()
            pygame.display.update()
        elif next_screen == "main_menu":
            self.main_menu_screen()
            pygame.display.update()
        elif next_screen == "credits":
            self.credits()
            pygame.display.update()

    def run(self):
        self.main_menu_screen()
        self.fps.tick(60)

        while True:
            self.event_handler()

if __name__ == "__main__":
    game_width = input("ENTER WINDOW WIDTH: ")
    game_height = input("ENTER WINDOW HEIGHT: ")
    game_grid_size = input("ENTER TIC TAC TOE BOARD SIZE: ")
    game_best_of = input("2-PLAYER MODE ONLY - ENTER BEST OF: ")
    game = GUIManager(int(game_width), int(game_height), int(game_best_of), int(game_grid_size))
    game.run()


