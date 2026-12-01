import pygame
import random
import time

class GameInstance:

    def __init__(self):
        '''only works on 400*300 windows (rendering)'''
        self.padel = 200
        self.padel_size = 40
        self.entity = (-1, -1, 0, 0)

    def reset(self):
        self.padel = 200
        self.entity = (-1, -1, 0, 0)

    def add_ball(self):
        self.entity = (random.randint(0, 400), 0, random.randint(0, 10), 10)


    def render(self, surface):
        surface.fill((0, 0, 0))

        pygame.draw.circle(surface, (255, 0, 0), (self.entity[0], self.entity[1]), 20)
        pygame.draw.rect(surface, (0, 255, 0), (self.padel-self.padel_size/2, 270, self.padel_size, 10))
        pygame.display.flip()


    def action(self, action):
        if action == 1:
            padel+=5
        elif action == 2:
            padel-=5


    def update(self):                   #value returned is score
        x, y, dx, dy = self.entity

        x+=dx
        y+=dy

        if y>300:
            return -1                    #return failure
        
        if int(x) not in range(400):
            dx=-dx                      #ball bounces

        if y==260 and x in range(self.padel-self.padel_size//2, self.padel+self.padel_size//2):
            self.entity = (-1, -1, 0, 0)
            return 1                    #return success
        
        self.entity = (x, y, dx, dy)
        
        return 0                        #return default
if __name__=="__main__":
    window = pygame.display.set_mode((400, 300))
    game = GameInstance()
    while game.update()!=-1:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                quit()
            if event.type==pygame.KEYDOWN:
                game.add_ball()
        game.render(window)
        time.sleep(0.2)
    print(game.entity)