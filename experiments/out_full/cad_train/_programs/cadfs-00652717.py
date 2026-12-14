import sand3d as s3d

WIDTH = 30.83
DEPTH = 15.8
HEIGHT = 9.6
WALL_THICKNESS = 1.2

shell = s3d.extrude("ShelledRectangularSolid", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.pocket(shell, s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=shell.face("top"))
s3d.at(shell, x=1.17, y=13.28, z=25)