
#import and initialize pygame
import pygame

pygame.init()

#Create a surface to draw shapes
screen=pygame.display.set_mode((800,600))

#colors
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

screen.fill("pink")

#create a rectangle class - blueprint of an object
#It has functions and properties of objects
class Rect():
  #init is an inbulit function - properties or attributes
  def __init__(self,color, dimensions):
    self.screen=screen
    self.rect_color=color
    self.rect_dimensions=dimensions

  #function or methods - user defined
  def draw_rect(self):
   self.rect_draw= pygame.draw.rect(self.screen,self.rect_color, self.rect_dimensions)

#Create Objects - instance of class
#init function gets called itself, when an Object is created
greenRect=Rect(green,(50, 20, 100, 120))

#objectName.functionName()
greenRect.draw_rect()

redRect=Rect(red,(150, 200, 200, 150))
redRect.draw_rect()

blueRect = Rect(blue, (300, 400, 200, 200))
blueRect.draw_rect()

purpleRect=Rect("purple",(500,200,150,150))
purpleRect.draw_rect()

while True:
  pygame.display.update()
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
