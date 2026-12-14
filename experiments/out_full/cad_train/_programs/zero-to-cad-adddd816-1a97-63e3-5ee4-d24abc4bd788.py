import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
HOLE_CIRCLE_RADIUS = 20.0
HOLE_COUNT = 5
EDGE_CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH - 2 * GROOVE_WIDTH, PLATE_DEPTH - 2 * GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("bottom"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), on=plate.face("top"))
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))