import pygame as p
from Chess import ChessEngine

WIDTH = HEIGHT = 512 #400 IS ANOTHER OPTION
DIMENSION = 8 #dimensions of a chess board are 8x8
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15 #for animations later on
IMAGES = {}




def loadImages():
    IMAGES['wp'] = p.image.load("images/wp.png")
    