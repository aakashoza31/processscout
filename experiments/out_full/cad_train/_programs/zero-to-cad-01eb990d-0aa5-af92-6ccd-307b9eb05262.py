import sand3d as s3d

CAP_WIDTH = 80.0
CAP_DEPTH = 60.0
CAP_HEIGHT = 20.0
CHAMFER_DISTANCE = 2.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 8.0
BOSS_SPACING_X = 20.0
BOSS_SPACING_Y = 20.0
NUM_BOSS_X = 3
NUM_BOSS_Y = 2
CENTRAL_HOLE_DIAMETER = 12.0

body = s3d.extrude("Cap", s3d.rect(CAP_WIDTH, CAP_DEPTH, chamfer=CHAMFER_DISTANCE), CAP_HEIGHT)
bosses = s3d.extrude("Boss", s3d.polygon(6, BOSS_RADIUS), BOSS_HEIGHT)
bosses = s3d.at(bosses, z=CAP_HEIGHT)
bosses = s3d.at(bosses, on=s3d.grid(NUM_BOSS_X, NUM_BOSS_Y, BOSS_SPACING_X, BOSS_SPACING_Y))
s3d.join(body, bosses)
s3d.hole(body, CENTRAL_HOLE_DIAMETER, depth=CAP_HEIGHT + BOSS_HEIGHT, on=(0, 0))