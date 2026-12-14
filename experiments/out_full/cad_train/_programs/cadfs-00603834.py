import sand3d as s3d

WIDTH = 25.0
LENGTH = 31.0
HEIGHT = 28.0
WALL = 3.0
BASE_HEIGHT = 9.0

channel = s3d.extrude("U_channel", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, HEIGHT), (WIDTH / 2 - WALL, HEIGHT), (WIDTH / 2 - WALL, BASE_HEIGHT), (-WIDTH / 2 + WALL, BASE_HEIGHT), (-WIDTH / 2 + WALL, HEIGHT), (-WIDTH / 2, HEIGHT)]), LENGTH, on=s3d.Frame((0, LENGTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))