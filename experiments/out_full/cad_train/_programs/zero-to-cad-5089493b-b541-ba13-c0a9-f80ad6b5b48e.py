import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
MOUNTING_RADIUS = 35.0
CHAMFER_SIZE = 0.5

plate = s3d.cylinder("Plate", PLATE_DIAMETER, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(PLATE_DIAMETER - 2 * GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BOSS_HEIGHT, on=plate.face("top"))
s3d.hole(plate, COUNTERSINK_DIAMETER, depth=PLATE_THICKNESS, on=s3d.ring(4, MOUNTING_RADIUS, angle=90))
s3d.chamfer(plate, CHAMFER_SIZE, edges="hole", angle=30)