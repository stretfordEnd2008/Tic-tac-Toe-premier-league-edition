#Klasse von Button
class Button():

    #Die Eigenschaften der Tasten
    def __init__(self, image, pos, text_input, font, base_color, hover_color):
        self.image = image
        self.xPos = pos[0]
        self.yPos = pos[1]
        self.font = font
        self.base_color = base_color
        self.hover_color = hover_color
        self.text_input = text_input
        self.text = self.font.render(self.text_input, True, self.base_color)
        if self.image is None:
            self.image = self.text
        self.rect = self.image.get_rect(center=(self.xPos, self.yPos))
        self.text_rect = self.text.get_rect(center=(self.xPos, self.yPos))

    #Zeigt Farbaenderung der Buttons an
    def update(self, display):
        if self.image is not None:
            display.blit(self.image, self.rect)
        display.blit(self.text, self.text_rect)

    #Pruefen, ob man darauf klickt
    def checkInput(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            return True
        return False
    
    #Aendert die Farbe der Buttons, wenn Mauszeiger darueber ist
    def changeColor(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            self.text = self.font.render(self.text_input, True, self.hover_color)
        else:
            self.text = self.font.render(self.text_input, True, self.base_color)


