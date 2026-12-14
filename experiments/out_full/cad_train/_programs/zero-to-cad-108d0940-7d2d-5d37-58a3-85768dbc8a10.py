import sand3d as s3d

WIDTH = 80.0
HEIGHT = 40.0
THICKNESS = 8.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 12.0
NUM_SLOTS = 5
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 4.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 5.0

body = s3d.extrude("ZSpacer", s3d.rect(WIDTH, HEIGHT), THICKNESS)
cutter = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 2 * CHAMFER_DISTANCE)
cutters = s3d.at(cutter, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING), z=-CHAMFER_DISTANCE)
s3d.cut(body, cutters)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(body, FILLET_RADIUS, edges="top")