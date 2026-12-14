import sand3d as s3d

LENGTH = 100
WIDTH = 80
THICKNESS = 5
RIB_WIDTH = 6
RIB_HEIGHT = 3
BOSS_RADIUS = 12
BOSS_HEIGHT = 4
HOLE_COUNT = 11
RING_RADIUS = 30
HOLE_DIAMETER = 6
COUNTERSINK_DIAMETER = 12
COUNTERSINK_ANGLE = 90
CHAMFER_SIZE = 0.5

TOTAL_TOP = THICKNESS + RIB_HEIGHT + BOSS_HEIGHT

plate = s3d.box("base", LENGTH, WIDTH, THICKNESS)
rib = s3d.at(s3d.box("rib", LENGTH - 2 * RIB_WIDTH, WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(plate, rib)
boss_base_height = BOSS_HEIGHT - CHAMFER_SIZE
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, boss_base_height), z=THICKNESS + RIB_HEIGHT)
boss_cap = s3d.at(s3d.cone("boss_chamfer", BOSS_RADIUS * 2, CHAMFER_SIZE, d2=2 * (BOSS_RADIUS - CHAMFER_SIZE)), z=THICKNESS + RIB_HEIGHT + boss_base_height)
s3d.join(plate, boss, boss_cap)
s3d.hole(plate, HOLE_DIAMETER, depth=TOTAL_TOP + 2 * THICKNESS, on=s3d.ring(HOLE_COUNT, RING_RADIUS))