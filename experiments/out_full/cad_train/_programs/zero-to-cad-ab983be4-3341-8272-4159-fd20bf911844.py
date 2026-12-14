import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
CENTRAL_CUT_WIDTH = 30.0
CENTRAL_CUT_HEIGHT = 20.0
CENTRAL_CUT_DEPTH = 5.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 8.0
RIB_OFFSET_FRACTION = 0.3
RIB_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
HOLE_OFFSET_Y = BASE_WIDTH / 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
BOSS_HOLE_DIAMETER = 3.0
BOSS_HOLE_DEPTH = 5.0

rib_center_offset = BASE_LENGTH * RIB_OFFSET_FRACTION
body = s3d.at(s3d.box("Body", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=BASE_THICKNESS)
s3d.pocket(body, s3d.rect(CENTRAL_CUT_WIDTH, CENTRAL_CUT_HEIGHT), depth=CENTRAL_CUT_DEPTH)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, HOLE_OFFSET_Y))

def rib(x):
    part = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, BASE_THICKNESS), RIB_HEIGHT), x=x, z=BASE_THICKNESS * 2)
    s3d.chamfer(part, RIB_CHAMFER, edges="top")
    return part

s3d.join(body, rib(-rib_center_offset), rib(rib_center_offset))
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT + 0.1)
s3d.hole(boss, BOSS_HOLE_DIAMETER, depth=BOSS_HOLE_DEPTH, on=(0, 0))
boss = s3d.at(boss, y=-HOLE_OFFSET_Y, z=-0.1)
s3d.join(body, boss)