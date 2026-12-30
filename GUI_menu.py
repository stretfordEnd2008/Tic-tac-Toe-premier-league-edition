import pygame
import sys
from GUI_objects import Button

class game_main_menu:
    def __init__(self, display, d_width, d_height, pl_theme, icon, white, gray, black, hover_color, font, button_font, font_fps, fps):
        #Konstruktor der GUI initialisieren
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

        self.pl_logo = pygame.image.load('assets/pl_logo.png')
        pygame.display.set_icon(self.pl_icon)

        if self.width < 1275:
            self.pl_logo_pos = self.pl_logo.get_rect(center=(self.width/2, self.height-155))
        else:
            self.pl_logo_pos = self.pl_logo.get_rect(bottomleft=(self.display_rect.bottomleft))

    #Das Hauptmenue
    def update(self):

        while True:

            self.fps.tick(60)

            self.display.fill(self.pl_theme)
            self.display.blit(self.pl_logo, self.pl_logo_pos)
        
            #Anzeigen der Anzahl von Bildern pro Sekunde auf dem Spielmenue (FPS)
            fps_text = self.fontFPS.render('FPS: ' + str(round(self.fps.get_fps(), 2)), True, self.white)
            fps_text_pos = fps_text.get_rect(topleft=(0,0))

            self.display.blit(fps_text, fps_text_pos)

            #Variable, die die Positionen der Mauszeiger verfolgt
            menu_mouse_pos = pygame.mouse.get_pos()

            #Text des Menues und deren Position im Menue
            menu_text = self.font.render('TIC TAC TOE', True, self.white)
            menu_text_pos = menu_text.get_rect(center=(self.width/2, self.height/5))

            #Anzeigen der Buttons
            #Fuer Details siehe Buttons-Klasse in GUI-objects.py
            play_Button = Button(image=None, 
                             pos=(self.width/2, self.height/3 + 35), 
                             text_input='PLAY', 
                             font=self.fontButton,
                             base_color=self.white, 
                             hover_color=self.color_hover)
            credits_Button = Button(image=None, 
                                pos=(self.width/2, self.height/3 + 85), 
                                text_input='CREDITS', 
                                font=self.fontButton, 
                                base_color=self.white, 
                                hover_color=self.color_hover)
            exit_Button = Button(image=None, 
                             pos=(self.width/2, self.height/3 + 135), 
                             text_input='EXIT', 
                             font=self.fontButton, 
                             base_color=self.white, 
                             hover_color=self.color_hover)
        
            self.display.blit(menu_text, menu_text_pos)

            #Diese for-Schleife ermöglicht das Abdunkeln der Buttons, solange Mauszeiger darauf ist
            for button in [play_Button, credits_Button, exit_Button]:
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
                    if play_Button.checkInput(menu_mouse_pos):
                        return "g_select_screen"
                    if credits_Button.checkInput(menu_mouse_pos):
                        return "credits"
                    if exit_Button.checkInput(menu_mouse_pos):
                        pygame.quit()
                        sys.exit()

            pygame.display.update()