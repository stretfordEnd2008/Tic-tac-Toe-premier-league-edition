import pygame
import random
from GUI_objects import Button

class game_on_GUI_aiez:
    def __init__(self, display, width, height, background, icon, fontFPS, font, button_font, grid_size, board_color, white, hover_color):
        pygame.init()
        self.fps = pygame.time.Clock()
        self.width = width
        self.height = height
        self.displayCurrent = display
        pygame.display.set_icon(icon)
        self.displayCur_rect = self.displayCurrent.get_rect() 

        #Spielfeld wird initialsiert und speichert alle noetigen Symbole fuer saemtliche check-Methoden
        #2D-Liste, weil Pygame keine 1D-Liste als Tic Tac Toe Spielfeld zeichnen kann
        #Ist so auch einfacher fuer check-Methoden
        self.board2 = [[' ' for _ in range(grid_size)] for _ in range(grid_size)]

        #Liste speichert alle eingefuegten Symbole
        self.picked_logo = []
        self.picker = 0 
        self.lp = {}

        #grid_size = 3 fuer 3x3 Spielfeld, 4 fuer 4x4, etc.
        self.grid_size = grid_size

        #wie gross ein einzelnes Feld ist
        self.box_size = 180

        #Mitte des PyGame Fensters
        self.center_x = width // 2 

        # +90 um Platz fuer Anzeige zu machen
        self.center_y = height // 2 + 100

        #Die Hoehe und Breite des Spielfeldes insgesamt
        self.board_width = self.grid_size * self.box_size
        self.board_height = self.grid_size * self.box_size

        #Anfangspositionen der Linien
        self.start_x = self.center_x - self.board_width // 2 #senkrechte
        self.start_y = self.center_y - self.board_height // 2 #waagerechte

        self.pl_theme = background
        self.fontFPS = fontFPS
        self.font = font
        self.fontButton = button_font
        if self.width >= 1350:
            self.font_sp = pygame.font.Font('assets/premier-league.ttf', size=45)
        else:
            self.font_sp = pygame.font.Font('assets/premier-league.ttf', size=30)

        self.yellow = board_color
        self.white = white
        self.color_hover = hover_color
        self.player_turn = True
        self.game_over = False
        self.winner_d = False
        self.game_started = False
        self.player1 = None
        self.player2 = None

        #Counters for Bo3, Bo5
        self.a = 0
        self.b = 0

        self.first_p = None
        self.second_p = None
        
        self.mancity_logo = pygame.image.load('assets/man_city_20.png')
        self.manutd_logo = pygame.image.load('assets/man_utd_24.png')
        self.liverpool_logo = pygame.image.load('assets/liverpool_fc_40.png')
        self.arsenal_logo = pygame.image.load('assets/arsenalfc.png')
        self.chelsea_logo = pygame.image.load('assets/chelseafc_s.png')
        self.tottenham_logo = pygame.image.load('assets/tottenham_s.png')

        self.logos = [self.mancity_logo, 
                      self.tottenham_logo,
                      self.manutd_logo, 
                      self.liverpool_logo,
                      self.arsenal_logo,
                      self.chelsea_logo
                    ]
        
        self.logo_positions = [pygame.Rect(self.center_x - 345, self.center_y - 240, 200, 200),
                               pygame.Rect(self.center_x - 90, self.center_y - 220, 150, 150),
                               pygame.Rect(self.center_x + 110, self.center_y - 240, 200, 200),
                               pygame.Rect(self.center_x - 320, self.center_y, 150, 177),
                               pygame.Rect(self.center_x - 90, self.center_y + 20, 150, 150),
                               pygame.Rect(self.center_x + 140, self.center_y, 148, 200)
                               ]

        self.team_names = ["Manchester City",
                           "Tottenham Hotspur", 
                           "Manchester United", 
                           "Liverpool",
                           "Arsenal",
                           "Chelsea"
                           ]

    #Anzeige der Anzahl von Bildern pro Sekunde (FPS)
    def set_fps(self):
        self.fps.tick(60)
    
    def reset_board(self):
        self.board2 = [[' ' for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.winner_d = False
        self.player_turn = True
        self.game_over = False

    def choose_team(self):
        choose_text = self.font.render("Choose PL Team", True, self.white)
        choose_text_rect = choose_text.get_rect(center=(self.center_x, self.center_y // 2 - 80))
        self.displayCurrent.blit(choose_text, choose_text_rect)

        clicked_logo = None
        while True:
            self.set_fps()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    for i, pos in enumerate(self.logo_positions):
                        if pos.collidepoint(pygame.mouse.get_pos()):
                            clicked_logo = i
                            break

                #Zeichnet alle Logos, die gewaehlt wurden
                    for i, (logo, logo_pos) in enumerate(zip(self.logos, self.logo_positions)):
                        if i == clicked_logo:
                            pygame.draw.rect(self.displayCurrent, self.yellow, logo_pos, 2) 
                        logo_rect = logo.get_rect(center=logo_pos.center)
                        self.displayCurrent.blit(logo, logo_rect)

                    pygame.display.update()

                #Speichert das geklickte Logo in self.picked_logo und 
                #prueft, ob in der genannten Liste zwei Logos gewaehlt wurden.
                    if clicked_logo is not None and clicked_logo not in self.picked_logo:
                        self.picked_logo.append(clicked_logo)

                        if len(self.picked_logo) == 2:
                            self.player1 = self.team_names[self.picked_logo[0]]
                            self.lp[self.player1] = self.logos[self.picked_logo[0]]

                            self.player2 = self.team_names[self.picked_logo[1]]
                            self.lp[self.player2] = self.logos[self.picked_logo[1]]

                            pygame.time.wait(1500)
                            self.game_started = True
                            return

    #"Random-Algorithmus" fuer einfachen CPU-Spieler
    #Selbst erarbeitet - inspiriert von Himanshu
    def easy_ai(self):
        row = random.randint(0, self.grid_size-1)
        col = random.randint(0, self.grid_size-1)
        if self.board2[row][col] == ' ':
            return row, col 
        else: 
            return self.easy_ai()

    #Zeichne das Spielfeld 
    def draw_grid(self):
        player2_text = self.font_sp.render(f"CPU player: {self.player2}", True, self.white)
        p2_text_rect = player2_text.get_rect(center=(363, 41))
        self.displayCurrent.blit(player2_text, p2_text_rect)

        player1_text = self.font_sp.render(f"You: {self.player1}", True, self.white)
        p1_text_rect = player1_text.get_rect(center=(360, 13))
        self.displayCurrent.blit(player1_text, p1_text_rect)

        for i in range(1, self.grid_size):
        
        #senkrechte Linien zeichnen
            pygame.draw.line(self.displayCurrent, self.yellow, (self.start_x + i * self.box_size, self.start_y),
                            (self.start_x + i * self.box_size, self.start_y + self.board_height), 2)
        
        #waagerechte Linien zeichnen    
            pygame.draw.line(self.displayCurrent, self.yellow, (self.start_x, self.start_y + i * self.box_size),
                            (self.start_x + self.board_width, self.start_y + i * self.box_size), 2)
            
        #Border bzw. Outline des Spielfelds - effizienter als 4 Linien zeichnen, um daraus Quadrat zu bilden
            pygame.draw.rect(self.displayCurrent, self.yellow, 
                             pygame.Rect(self.start_x, self.start_y, self.board_width + 2, self.board_height + 2), 3)

    #Zeichne jeweilige Team-Logos auf dem Spielfeld
    #c = self.font.render(char, True, self.yellow)
    def draw_char(self, row, col):
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            logo_content = self.board2[row][col] 

            #Prueft, ob das gewaehlte in logo_content ein Bild ist
            if isinstance(logo_content, pygame.Surface):  
                logo_surface = logo_content
                c_rect = logo_surface.get_rect(center=(col * self.box_size + self.start_x + self.box_size // 2,
                                                   row * self.box_size + self.start_y + self.box_size // 2))
                self.displayCurrent.blit(logo_surface, c_rect)


    def is_draw(self):
        return all(symbol != ' ' for row in self.board2 for symbol in row) and not self.check_winner()
            
    #Prueft die Bedingungen fuer Siege
    #Himanshus Spiellogik - gleiches Prinzip, Logos in bestimmten Indizes der Liste self.board2 werden verglichen, 
    #wobei die jeweiligen Indizes durch die Koordinaten - Zeile & Spalte (row & col) dort bestimmt sind, wo jeweilige Logos eingesetzt werden.
    def check_winner(self): 

        #jeweilige Logos in allen Boxen einer row (Zeile) muessen mit Symbol in row[0] uebereinstimmen und nicht leer sein 
        for row in self.board2:
            if all(char == row[0] and char != ' ' for char in row):
                #access the team name of the char that is same in one box of the row since it is the same for the whole row
                return next((key for key, val in self.lp.items() if val == row[0]), None)

        #jeweilige Logos in allen Boxen einer col (Spalte) muessen mit Symbol im obersten Box der Spalte uebereinstimmen ([row=0][col]) und nicht leer sein
        for col in range(self.grid_size):
            if all(self.board2[row][col] == self.board2[0][col] and self.board2[row][col] != ' ' for row in range(self.grid_size)):
                #access the team name of the char that is same in box of a column since it is the same for the whole column
                return next((key for key, val in self.lp.items() if val == self.board2[0][col]), None)
            
        if all(self.board2[i][i] == self.board2[0][0] and self.board2[i][i] != ' ' for i in range(self.grid_size)):
            #access the team name of the char that is the same in one part of diagonal since it is the same \ diagonally 
            return next((key for key, val in self.lp.items() if val == self.board2[0][0]), None)
        
        if all(self.board2[i][self.grid_size - 1 - i] == self.board2[0][self.grid_size - 1] and
               self.board2[i][self.grid_size - 1 - i] != ' ' for i in range(self.grid_size)):
            #access the team name of the char that is the same in one part of diagonal since it is the same / diagonally 
            return next((key for key, val in self.lp.items() if val == self.board2[0][self.grid_size-1]), None)

        return None

    #Zeigt das gesamte Spiel auf PyGame GUI-Fenster an
    #Samt FPS-Anzeige und Taste, wodurch man zum Hauptmenue zurueckkehrt
    def update(self):
        player_turn = True
        cpu_turn = False
        while True:
            game_mouse_pos = pygame.mouse.get_pos()
            self.set_fps()
            self.displayCurrent.fill(self.pl_theme)
            
            fps_text = self.fontFPS.render('FPS: ' + str(round(self.fps.get_fps(), 2)), True, self.white)
            fps_text_pos = fps_text.get_rect(bottomleft=self.displayCur_rect.bottomleft)
            self.displayCurrent.blit(fps_text, fps_text_pos)

            if not self.game_started:
                self.choose_team()
                
            else:
                self.exit_button = Button(image=None, 
                            pos=(self.width * 11/12, self.height * 12/13), 
                            text_input="QUIT", 
                            font=self.fontButton, 
                            base_color=self.white, 
                            hover_color=self.color_hover)

                self.exit_button.changeColor(game_mouse_pos)
                self.exit_button.update(self.displayCurrent)

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if self.exit_button.checkInput(game_mouse_pos):
                            return "main_menu"
                        
                        if not self.game_over:
                    #Position des Mauszeigers wird ermittelt
                            mouse_x, mouse_y = game_mouse_pos
                            adj_mouse_x = mouse_x - self.start_x
                            adj_mouse_y = mouse_y - self.start_y

                    #Ermittelt anhand obiger Rechnungen, in welchem Feld sich der Mauszeiger befindet 
                            col = int(adj_mouse_x // self.box_size)
                            row = int(adj_mouse_y // self.box_size)

                            if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
                                if self.board2[row][col] == ' ' and player_turn:
                                        self.board2[row][col] = self.logos[self.picked_logo[0]]
                                        player_turn = not player_turn

                                        if self.is_draw():
                                            cpu_turn = False
                                            player_turn = False
                                            for i, row in enumerate(self.board2):
                                                for k in range(len(row)):
                                                    self.draw_char(i,k)

                                            self.draw_grid()  

                                            #Zeigt den Text beim Unentschieden fuer 1000/60 Sekunden an.
                                            # Unbehobener BUG: Der entsprechende Text wird nicht angezeigt, wenn das Spiel unentschieden endet.
                                            # Der Bug hat anscheinend mit der Änderung der Textgröße zu tun, 
                                            # weil der Text nach Änderung der font_sp auf 75 bei Bildschirmweite von mindestens 1350 Pixeln
                                            # und 40 bei weniger als 1350 Pixeln (ursprüngliche Einstellungen)
                                            # noch angezeigt werden konnte.
                                            d_text = self.font_sp.render("TIED UP - TRY AGAIN NEXT TIME", True, self.white)
                                            d_text_rect = d_text.get_rect(center=(self.center_x, self.center_y - self.board_height // 2 - 70))
                                            self.displayCurrent.blit(d_text, d_text_rect)

                                            pygame.display.update()

                                            pygame.time.wait(2500)
                                            return "main_menu"

                                        cpu_turn = True

                    if cpu_turn and not self.game_over:

                        cpu_move = self.easy_ai()
                        if cpu_move:
                            row, col = cpu_move
                            self.board2[row][col] = self.logos[self.picked_logo[1]]
                            cpu_turn = False
                            player_turn = True

                #jeweilige Logos werden auf dem Board gezeichnet, stets nach jeder Frame
                for i, row in enumerate(self.board2):
                    for k in range(len(row)):
                        self.draw_char(i,k)

                self.draw_grid()

                #ADD BEST OF MODE - IT DOES WORK HERE AS WELL
                winner = self.check_winner()
                if winner:
                    cpu_turn = False
                    player_turn = False   

                    w_text = self.font_sp.render(f"{winner} wins", True, self.white)
                    w_text_rect = w_text.get_rect(center=(self.center_x, self.center_y - self.board_height// 2 - 70))
                    self.displayCurrent.blit(w_text, w_text_rect)
                    pygame.display.update()

                    pygame.time.wait(2500)
                    self.game_over = True
                    self.winner_d = True
                    return "main_menu"
                
            pygame.display.update()