import sand3d as s3d
WIDTH = 100.0
HEIGHT = 120.0
DEPTH = 75.0
WALL = 4.0
outer = s3d.box("ShelledRectangularSolid", WIDTH, HEIGHT, DEPTH)
s3d.pocket(outer, s3d.rect(WIDTH - 2 * WALL, HEIGHT - 2 * WALL), depth=DEPTH - WALL, on=outer.face("top"))