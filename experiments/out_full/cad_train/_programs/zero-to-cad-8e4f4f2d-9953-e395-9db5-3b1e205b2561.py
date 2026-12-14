import sand3d as s3d

WIDTH = 80.0
HEIGHT = 50.0
THICKNESS = 10.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 6.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 10.0
CHAMFER_DISTANCE = 2.0

RIB_X = -(WIDTH / 2 - RIB_WIDTH / 2 - 5)
SIDE_CUT_X = -WIDTH / 2 + SLOT_DEPTH / 2

body = s3d.box("Body", WIDTH, HEIGHT, THICKNESS)
s3d.cut(body, s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, THICKNESS))

rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, x=RIB_X, z=THICKNESS / 2 - RIB_THICKNESS / 2, on=s3d.grid(1, 2, 0, RIB_SPACING))
s3d.join(body, ribs)

side_slot = s3d.box("Side slot cutter", SLOT_DEPTH, SLOT_LENGTH, SLOT_WIDTH)
s3d.cut(body, s3d.at(side_slot, x=SIDE_CUT_X))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET_X).move(y=-HOLE_OFFSET_Y))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")