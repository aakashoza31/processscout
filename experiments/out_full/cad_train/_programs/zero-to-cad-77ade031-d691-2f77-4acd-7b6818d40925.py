import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_CUT_RADIUS = 5.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 3.0
RADIAL_RADIUS = 25.0
HOLE_DIAMETER = 5.0
RADIAL_HOLE_COUNT = 8
SLOT_LENGTH = 15.0
SLOT_WIDTH = 3.0
RADIAL_SLOT_COUNT = 8
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, chamfer=CORNER_CUT_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(RADIAL_HOLE_COUNT, RADIAL_RADIUS))
slots = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * PLATE_THICKNESS, both=True)
s3d.cut(plate, s3d.at(slots, on=s3d.ring(RADIAL_SLOT_COUNT, RADIAL_RADIUS)))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=30)
