import sand3d as s3d

WIDTH = 80.0
DEPTH = 20.0
LENGTH = 5.0
WALL = 3.0
CHAMFER = 0.5
RIB_COUNT = 3
RIB_WIDTH = 4.0
RIB_DEPTH = 6.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
SLOT_WIDTH = 8.0
SLOT_TOP_WIDTH = 10.0
SLOT_TOP_THICKNESS = 3.0
STEM_DEPTH_FACTOR = 0.5
SET_SCREW_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 2.0
SET_SCREW_OFFSET = 10.0

inner_depth = DEPTH - 2 * WALL
stem_depth = inner_depth * STEM_DEPTH_FACTOR
top_center_y = -inner_depth / 2 + SLOT_TOP_THICKNESS / 2
stem_center_y = -(inner_depth / 2 - stem_depth / 2)
slot = s3d.box("slot", SLOT_WIDTH, stem_depth, LENGTH + 2 * CHAMFER)
slot = s3d.at(slot, y=stem_center_y, z=-CHAMFER)
top_slot = s3d.box("top slot", SLOT_TOP_WIDTH, SLOT_TOP_THICKNESS, LENGTH + 2 * CHAMFER)
top_slot = s3d.at(top_slot, y=top_center_y, z=-CHAMFER)
base = s3d.box("base", WIDTH, DEPTH, LENGTH)
s3d.chamfer(base, CHAMFER, angle=45)
s3d.cut(base, slot, top_slot)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=LENGTH)
s3d.join(base, ribs)
side = s3d.Frame((WIDTH / 2, SET_SCREW_OFFSET, LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(base, SET_SCREW_DIAMETER, on=side, cbore=(CBORE_DIAMETER, CBORE_DEPTH))