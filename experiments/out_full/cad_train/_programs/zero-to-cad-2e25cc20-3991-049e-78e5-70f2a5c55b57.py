import sand3d as s3d

FLANGE_OUTER_RADIUS = 45.0
FLANGE_THICKNESS = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
RIB_OUTER_RADIUS = 35.0
RIB_INNER_RADIUS = 20.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 3.2
HOLE_CIRCLE_RADIUS = 30.0
NUM_HOLES = 12
CHAMFER_WIDTH = 0.5

flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), z=RIB_HEIGHT)
rib = s3d.at(s3d.tube("annular rib", 2 * RIB_OUTER_RADIUS, 2 * RIB_INNER_RADIUS, RIB_HEIGHT))
boss_straight_height = BOSS_HEIGHT - CHAMFER_WIDTH
boss_straight = s3d.at(s3d.cylinder("boss straight", 2 * BOSS_RADIUS, boss_straight_height), z=RIB_HEIGHT + FLANGE_THICKNESS)
boss_chamfer = s3d.at(s3d.cone("boss top chamfer", 2 * BOSS_RADIUS, CHAMFER_WIDTH, d2=2 * (BOSS_RADIUS - CHAMFER_WIDTH)), z=RIB_HEIGHT + FLANGE_THICKNESS + boss_straight_height)
s3d.join(flange, rib, boss_straight, boss_chamfer)