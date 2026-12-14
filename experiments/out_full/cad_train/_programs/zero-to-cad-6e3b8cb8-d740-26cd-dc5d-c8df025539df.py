import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 6.0
RIM_CHAMFER = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 4.0
GASKET_SEAT_WIDTH = 3.0
GASKET_SEAT_DEPTH = 2.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 25.0
MOUNTING_HOLE_CBORE_DIA = 6.5
MOUNTING_HOLE_CBORE_DEPTH = 2.5
FILLET_RADIUS = 1.0

boss_radius = BOSS_DIAMETER / 2
boss_straight_height = BOSS_HEIGHT - RIM_CHAMFER
boss_top_radius = boss_radius - RIM_CHAMFER
part = s3d.extrude("Part", s3d.circle(OUTER_DIAMETER), THICKNESS)
straight_boss = s3d.at(s3d.cylinder("boss straight", BOSS_DIAMETER, boss_straight_height), z=THICKNESS)
tapered_boss = s3d.at(s3d.cone("boss chamfer", BOSS_DIAMETER, RIM_CHAMFER, d2=2 * boss_top_radius), z=THICKNESS + boss_straight_height)
s3d.join(part, straight_boss, tapered_boss)
s3d.hole(part, MOUNTING_HOLE_DIA, on=s3d.ring(4, MOUNTING_HOLE_OFFSET, angle=360), depth=THICKNESS, cbore=(MOUNTING_HOLE_CBORE_DIA, MOUNTING_HOLE_CBORE_DEPTH))