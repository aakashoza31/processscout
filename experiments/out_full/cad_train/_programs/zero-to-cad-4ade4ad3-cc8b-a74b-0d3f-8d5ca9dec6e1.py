import sand3d as s3d

LEG_HEIGHT = 70.0
LEG_THICKNESS = 10.0
HORIZ_LENGTH = 50.0
HORIZ_THICKNESS = 12.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
CHAMFER = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 15.0
HOLE_ROWS = 3

base = s3d.cylinder("base", 2 * HORIZ_LENGTH, HORIZ_THICKNESS)
post = s3d.at(s3d.cylinder("post", 2 * LEG_THICKNESS, LEG_HEIGHT - HORIZ_THICKNESS), z=HORIZ_THICKNESS)
bracket = s3d.join(base, post)
s3d.chamfer(bracket, CHAMFER, angle=30)
s3d.hole(bracket, HOLE_DIAMETER)
