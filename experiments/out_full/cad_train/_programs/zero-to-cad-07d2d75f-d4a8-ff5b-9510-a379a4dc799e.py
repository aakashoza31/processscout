import sand3d as s3d

OVERALL_DIAMETER = 80.0
CAP_THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 25.0
CHAMFER_SIZE = 1.0
CLEARANCE_DEPTH = 4.0
CLEARANCE_DIA = 8.0

cap = s3d.cylinder("cap", OVERALL_DIAMETER, CAP_THICKNESS)
rib_outer = s3d.at(s3d.cylinder("rib outer", OVERALL_DIAMETER, RIB_HEIGHT), z=CAP_THICKNESS)
rib_inner = s3d.at(s3d.cylinder("rib inner", OVERALL_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=CAP_THICKNESS)
s3d.cut(rib_outer, rib_inner)
s3d.join(cap, rib_outer)
boss_straight = s3d.at(s3d.cylinder("boss straight", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_SIZE), z=CAP_THICKNESS)
boss_taper = s3d.at(s3d.cone("boss chamfer", BOSS_DIAMETER, CHAMFER_SIZE, d2=BOSS_DIAMETER - 2 * CHAMFER_SIZE), z=CAP_THICKNESS + BOSS_HEIGHT - CHAMFER_SIZE)
s3d.join(boss_straight, boss_taper)
s3d.join(cap, boss_straight)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, angle=360))
s3d.pocket(cap, s3d.circle(CLEARANCE_DIA), depth=CLEARANCE_DEPTH, on=s3d.Frame((0, 0, CAP_THICKNESS + BOSS_HEIGHT)))