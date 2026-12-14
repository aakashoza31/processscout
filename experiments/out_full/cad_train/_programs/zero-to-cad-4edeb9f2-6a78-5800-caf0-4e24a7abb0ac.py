import sand3d as s3d
BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_THICKNESS = 6
SUPPORT_WIDTH = 20
SUPPORT_THICKNESS = 4
BOSS_DIAMETER = 20
BOSS_HEIGHT = 12
HOLE_DIAMETER = 6
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 20
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
EDGE_CHAMFER = 2
base = s3d.extrude("Result", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
support_offset = BASE_WIDTH / 2 + SUPPORT_WIDTH / 2
support_bottom = BASE_THICKNESS - SUPPORT_THICKNESS / 2
supports = s3d.at(s3d.box("Support", SUPPORT_WIDTH, BASE_DEPTH, SUPPORT_THICKNESS), x=support_offset, z=support_bottom)
other_support = s3d.transform(s3d.copy(supports), mirror="x")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS - 0.5)
s3d.join(base, supports, other_support, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))