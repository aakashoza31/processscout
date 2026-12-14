import sand3d as s3d

OUTER_DIAMETER = 50.0
SPACER_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CENTRAL_HOLE_DIAMETER = 12.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 2.5
SLOT_COUNT = 6
CHAMFER_SIZE = 0.8

spacer = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_HEIGHT)
s3d.hole(spacer, CENTRAL_HOLE_DIAMETER)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH)
slot = s3d.at(slot, z=SPACER_HEIGHT / 2 - SLOT_DEPTH)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
s3d.cut(spacer, slots)
s3d.chamfer(spacer, CHAMFER_SIZE, edges="top bottom")