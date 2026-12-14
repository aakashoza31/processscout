import sand3d as s3d

WIDTH = 84.28
Y_BOTTOM = -23.02
Y_TOP = 98.04
HEIGHT = Y_TOP - Y_BOTTOM
DEPTH = 25.4
FILLET_RADIUS = 24.74
WALL_THICKNESS = 2.54
FILLET_SEGMENTS = 16

shell = s3d.extrude("Parametric shell", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.fillet(shell, FILLET_RADIUS, edges="top")
s3d.shell(shell, WALL_THICKNESS, open="bottom")