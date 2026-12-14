import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 10.0
CUTOUT_LENGTH = 40.0
CUTOUT_WIDTH = 20.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_EDGE_MARGIN = 8.0
NUM_HOLES = 7
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_OFFSET = 2.0
CHAMFER_SIZE = 1.0
SLOT_DEPTH = 5.0
SLOT_OFFSET_FROM_EDGE = 3.0

plate = s3d.at(s3d.box("plate", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS), z=4)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.cut(plate, s3d.at(s3d.box("central cutout", CUTOUT_LENGTH, CUTOUT_WIDTH, BLOCK_THICKNESS), z=-1))
slot_x = BLOCK_LENGTH / 2 - SLOT_OFFSET_FROM_EDGE - SLOT_DEPTH / 2
slot_width = BLOCK_WIDTH - 2 * SLOT_OFFSET_FROM_EDGE
slot_tool = s3d.box("slot cutter", SLOT_DEPTH, slot_width, BLOCK_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, x=slot_x, z=-1), s3d.at(s3d.copy(slot_tool), x=-slot_x, z=-1))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, (BLOCK_LENGTH - 2 * HOLE_EDGE_MARGIN) / (NUM_HOLES - 1)).move(z=4))
rib = s3d.box("bottom rib", RIB_WIDTH, BLOCK_LENGTH - 2 * RIB_OFFSET, RIB_THICKNESS)
s3d.chamfer(rib, CHAMFER_SIZE)
s3d.transform(rib, z=2)
s3d.join(plate, rib)