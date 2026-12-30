import pygame
import sys
from GUI_objects import Button

contributors = [
    "Concept/idea\nManh Dat Nguyen\nD.R. Himanshu",
    "Tic Tac Toe Developer(s)\nD.R. Himanshu\nManh Dat Nguyen",
    "Game Logic Developer(s)\nD.R. Himanshu",
    "Premier League consultant(s)\nManh Dat Nguyen\nD.R. Himanshu",
    "GUI Designer(s)\nManh Dat Nguyen",
    "GUI Developer(s)\nManh Dat Nguyen",
    "Game Tester(s)\nManh Dat Nguyen\nD.R. Himanshu",
    "Logo(s)\n\u00A9Arsenal F.C.\n\u00A9Chelsea F.C.\n\u00A9Liverpool F.C.\n\u00A9Manchester City F.C.\n\u00A9Manchester United F.C.\n\u00A9Tottenham Hotspur F.C.",
    "Music(s)\nPremier League Anthem\n\u00A92020 English Football Association (FA)",
    "Premier League Logo(s)\n Premier League\n\u00A92016 English Football Association (FA)",
    "\u00A92023-24 NM-DR Entertainment\nAll Rights Reserved",
    "Made with PyGame - Ver. 2.5.2\nAn open-source Python-based game engine\nwww.pygame.org"
    ]

class CreditsScreen:
    def __init__(self, display, width, height, fps):
        self.width = width
        self.height = height
        pygame.init()
        self.displayCurrent = display
        self.fps = fps

        self.font = pygame.font.Font('assets/premier-league.ttf', 35)
        self.text_color = (255, 255, 255)
        self.background_color = (44,0,51)
        self.color_hover = (105,105,105)

        #Aktueller Index des Listenelements, das angezeigt werden soll
        self.current_index = 0

        #Wie lange ein Listenelement angezeigt wird
        self.duration = 0

        self.credits_shown = False

        self.return_button = Button(image=None,
                                   pos=(self.width * 6 / 7, self.height * 10 / 11),
                                   text_input="RETURN",
                                   font=self.font,
                                   base_color=self.text_color,
                                   hover_color=self.color_hover)

    def update(self):
        
        #Ohne diesen Teil vor der while-Schleife zaehlt der current_index bereits auf 1 und ueberspringt damit den ersten Listenelement
        #Anpassung der if-Klausel ab Z. 86 verursacht Logikfehler
        self.displayCurrent.fill(self.background_color)

        self.return_button.changeColor(pygame.mouse.get_pos())
        self.return_button.update(self.displayCurrent)

        #Einzelne Elemente enthalten mehrere Textzeilen, was durch \n gekennzeichnet werden
        #contributor_lines speichert die jeweiligen Textzeilen
        contributor_lines = contributors[self.current_index].split('\n')

        #Position der ersten Zeile
        y_position = self.height/2 - 75

        #Position der naechsten Zeilen
        for line in contributor_lines:
            text_surface = self.font.render(line, True, self.text_color)
            text_rect = text_surface.get_rect(center=(self.width/2 - 20, y_position))
            self.displayCurrent.blit(text_surface, text_rect)
            
            #Jede einzelne Textzeile ist um 55 px in y-Richtung voneinander entfernt
            y_position += 55

        pygame.display.update()

        while not self.credits_shown:
            self.fps.tick(60)
            self.return_button.changeColor(pygame.mouse.get_pos())
            self.return_button.update(self.displayCurrent)

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.return_button.checkInput(pygame.mouse.get_pos()):
                        return "main_menu"
                    
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            #Die Zeit, in der ein Listenelement angezeigt wird.
            #In diesem Fall maximal 3 Sekunden oder 180 Frames/60 FPS.
            self.duration += 1
            if self.duration >= 180:
                self.duration = 0
                self.current_index += 1

                #Wenn die Liste komplett durchgegangen ist, also current_index hoeher als oder gleich die Anzahl der Listenelemente ist,
                #wird das "Abspann" beendet und sofort zum Hauptmenue mithilfe GUI-Transitioner gelangt.
                #Muss vor dem Anzeigen geschehen, sonst werden einige Elemente der Liste vom Anfang erneut angezeigt.
                if self.current_index >= len(contributors):
                    self.credits_shown = True  
                    return "main_menu"

                #Anzeigen der einzelnen Schoepfer nach Reihenfolge der Liste contributors
                if not self.credits_shown:
                    self.displayCurrent.fill(self.background_color)

                    self.return_button.changeColor(pygame.mouse.get_pos())
                    self.return_button.update(self.displayCurrent)

                    #siehe Kommentare Z.56-57
                    contributor_lines = contributors[self.current_index].split('\n')

                    #siehe Kommentar Z.59
                    y_position = self.height/2 - 75

                    #siehe Kommentare Z.62
                    for line in contributor_lines:
                        text_surface = self.font.render(line, True, self.text_color)
                        text_rect = text_surface.get_rect(center=(self.width/2 - 20, y_position))
                        self.displayCurrent.blit(text_surface, text_rect)

                        #siehe Kommentar Z.66
                        y_position += 55  

                    #Repariert den Logikfehler, dass beim vorletzten Listenelement keine Zeilenumbrueche erfolgen
                    if self.current_index == len(contributors) - 2:
                        y_position += 55

                    pygame.display.update()
