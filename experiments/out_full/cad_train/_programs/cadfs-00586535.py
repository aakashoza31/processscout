import sand3d as s3d

WIDTH = 39 * 2
LENGTH = 108.5 * 2
WALL_THICKNESS = 1.5
EXTRUDE_OFFSET = 25
EXTRUDE_DEPTH = 48

shell = s3d.box("Hollow rectangular shell", WIDTH, LENGTH, EXTRUDE_DEPTH)
s3d.pocket(shell, s3d.rect(WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), depth=EXTRUDE_DEPTH - WALL_THICKNESS, on=shell.face("top"))