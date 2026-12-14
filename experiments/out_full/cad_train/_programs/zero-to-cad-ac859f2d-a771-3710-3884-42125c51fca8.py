import sand3d as s3d
LENGTH_X = 80.0
LENGTH_Y = 50.0
THICKNESS = 12.0
CORNER_FILLET = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 12.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0

base = s3d.extrude("base", s3d.rect(LENGTH_X, LENGTH_Y, r=CORNER_FILLET), THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH_X - 2 * HOLE_OFFSET_X, LENGTH_Y - 2 * HOLE_OFFSET_Y))
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS)
s3d.cut(base, slot)
ribs = s3d.extrude("rib cutters", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(4, 1, RIB_THICKNESS + RIB_SPACING).move(x=-4))
s3d.cut(base, ribs)