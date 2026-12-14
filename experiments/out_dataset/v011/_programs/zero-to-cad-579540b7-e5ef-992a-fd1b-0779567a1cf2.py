import sand3d as s3d

OUTER_DIAMETER = 50.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
KEYWAY_DEPTH = 5.0
CHAMFER_DIST = 0.4
RIB_COUNT = 4
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 4
BOSS_WIDTH = 8.0
BOSS_HEIGHT = 3.0
BOSS_THICKNESS = 2.0

base = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=45)
keyway = s3d.at(s3d.box("keyway", KEYWAY_DEPTH, THICKNESS, 3 * THICKNESS), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=-THICKNESS)
s3d.cut(base, keyway)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_THICKNESS), x=OUTER_DIAMETER / 2 - BOSS_WIDTH / 2)
s3d.join(base, boss)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_HEIGHT / 2))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_DIAMETER / 2 - KEYWAY_DEPTH - HOLE_DIAMETER))