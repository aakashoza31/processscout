import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
BOSS_BASE = 30.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 2
CHAMFER_DISTANCE = 1.5

plate = s3d.extrude("Part", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER_DISTANCE), HEIGHT)
# Six vertices of the equilateral boss after clipping each corner by CHAMFER_DISTANCE.
CLIPPED_BOSS_OUTLINE = [(-0.75, 13.70), (0.75, 13.70), (12.24, -6.20), (11.49, -7.50), (-11.49, -7.50), (-12.24, -6.20)]
boss = s3d.extrude("Boss", s3d.poly(CLIPPED_BOSS_OUTLINE), BOSS_HEIGHT, on=plate.face("top"))
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))