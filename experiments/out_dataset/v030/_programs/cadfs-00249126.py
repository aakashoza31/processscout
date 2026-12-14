import sand3d as s3d

WIDTH = 43.4
LENGTH = 48.0
WALL = 3.0
BOTTOM = 3.0
DEPTH = 25.0
HOLE_D = 5.2
HOLE_Y = -16.5
FILLET = 1.0

section = s3d.poly([(-WIDTH / 2, LENGTH / 2), (-WIDTH / 2, -LENGTH / 2), (-WIDTH / 2 + WALL, -LENGTH / 2), (-WIDTH / 2 + WALL, LENGTH / 2 - BOTTOM), (WIDTH / 2 - WALL, LENGTH / 2 - BOTTOM), (WIDTH / 2 - WALL, -LENGTH / 2), (WIDTH / 2, -LENGTH / 2), (WIDTH / 2, LENGTH / 2)])
bracket = s3d.extrude("U_bracket", section, DEPTH)
s3d.hole(bracket, HOLE_D, on=s3d.Frame((0, HOLE_Y, DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.soften(bracket, FILLET, angle=30)