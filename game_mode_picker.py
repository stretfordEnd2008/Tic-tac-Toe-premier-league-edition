import pygame
import sys
from GUI_objects import Button

class gm_picker:
    def __init__(self, display, d_width, d_height, w_num, grid_size, yellow, pl_theme, icon, white, gray, black, hover_color, font, button_font, font_fps, fps):
        pygame.init()
        self.fps = fps
        self.width = d_width
        self.height = d_height
        self.pl_icon = icon

        #Neues Spiel-Fenster erzeugen und Titel des Fensters
        self.display = display
        self.display_rect = self.display.get_rect()
        pygame.display.set_caption('TIC TAC TOE: Premier League Edition')

        #Hintergrundfarbe der Premier League
        self.pl_theme = pl_theme

        self.w = w_num
        self.grid_size = grid_size
        self.yellow = yellow

        #Farben
        self.white = white
        self.gray = gray
        self.black = black

        #Farbe der Buttons wenn Mauszeiger darueber ist
        self.color_hover = hover_color

        #Schriftarten und -groessen der GUI
        self.font = font
        self.fontButton = button_font

        #Anzahl Bilder pro Sekunde (Frames per second)
        self.fontFPS = font_fps

        self.game_screen = None

    def update(self):
        while True:

            self.fps.tick(60)

            self.display.fill(self.pl_theme)
        
            #Anzeigen der Anzahl von Bildern pro Sekunde auf dem Spielmenue (FPS)
            fps_text = self.fontFPS.render('FPS: ' + str(round(self.fps.get_fps(), 2)), True, self.white)
            fps_text_pos = fps_text.get_rect(topleft=(0,0))

            self.display.blit(fps_text, fps_text_pos)

            #Variable, die die Positionen der Mauszeiger verfolgt
            menu_mouse_pos = pygame.mouse.get_pos()

            normal_Button = Button(image=None, 
                             pos=(self.width/2, self.height/3 + 35), 
                             text_input='2 PLAYER', 
                             font=self.fontButton,
                             base_color=self.white, 
                             hover_color=self.color_hover)
            easyai_Button = Button(image=None, 
                                pos=(self.width/2, self.height/3 + 85), 
                                text_input='VS EASY AI', 
                                font=self.fontButton, 
                                base_color=self.white, 
                                hover_color=self.color_hover)
            hardai_Button = Button(image=None, 
                             pos=(self.width/2, self.height/3 + 135), 
                             text_input='VS HARD AI', 
                             font=self.fontButton, 
                             base_color=self.white, 
                             hover_color=self.color_hover)
            return_Button = Button(image=None, 
                             pos=(self.width/2, self.height - 150), 
                             text_input='BACK TO MAIN MENU', 
                             font=self.fontButton, 
                             base_color=self.white, 
                             hover_color=self.color_hover)

            #Diese for-Schleife ermöglicht das Abdunkeln der Buttons, solange Mauszeiger darauf ist
            for button in [normal_Button, easyai_Button, hardai_Button, return_Button]:
                button.changeColor(menu_mouse_pos)
                button.update(self.display)

            #Das Spiel laeuft dann solange,
            #bis man das Fenster einfach schliesst oder ALT-F4 drueckt oder "Task beendet",
            #dann endet das Spiel
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                #Was die Buttons machen sollen, wenn darauf jeweils geklickt werden
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if normal_Button.checkInput(menu_mouse_pos):
                        return "normal_game"
                    if easyai_Button.checkInput(menu_mouse_pos):
                        return "ezai_game"
                    if hardai_Button.checkInput(menu_mouse_pos):
                        return "hardai_game"
                    if return_Button.checkInput(menu_mouse_pos):
                        return "main_menu"

            pygame.display.update()