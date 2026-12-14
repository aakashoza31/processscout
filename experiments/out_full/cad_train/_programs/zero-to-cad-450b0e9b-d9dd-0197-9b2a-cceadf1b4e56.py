import sand3d as s3d

BASE_RADIUS = 40.0
BASE_THICKNESS = 8.0
LIP_RADIAL_WIDTH = 6.0
LIP_HEIGHT = 4.0
CENTRAL_HOLE_DIAMETER = 12.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_COUNT = 6
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 3.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 2.0
CHAMFER_SIZE = 0.8

outer_radius = BASE_RADIUS + LIP_RADIAL_WIDTH
total_height = BASE_THICKNESS + LIP_HEIGHT
base = s3d.cylinder("base", 2 * outer_radius, total_height)
s3d.pocket(base, s3d.circle(2 * BASE_RADIUS), depth=LIP_HEIGHT, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, BASE_RADIUS + LIP_RADIAL_WIDTH / 2))
