import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 8.0
T_SLOT_HEIGHT = 20.0
T_SLOT_WIDTH_BOTTOM = 6.0
T_SLOT_WIDTH_TOP = 12.0
INNER_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_OFFSET = 12.0

plate = s3d.box("Leaf plate", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
slot = s3d.join(
    s3d.at(s3d.box("T-slot lower cutter", T_SLOT_WIDTH_BOTTOM, T_SLOT_HEIGHT, LEAF_THICKNESS), y=LEAF_WIDTH / 2 - T_SLOT_HEIGHT / 2),
    s3d.at(s3d.box("T-slot upper cutter", T_SLOT_WIDTH_TOP, LEAF_THICKNESS / 2, LEAF_THICKNESS), y=LEAF_WIDTH / 2 - LEAF_THICKNESS / 4)
)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, LEAF_LENGTH - 2 * HOLE_OFFSET, LEAF_WIDTH - 2 * HOLE_OFFSET).move(y=0))
rib = s3d.at(s3d.box("Central reinforcing rib", RIB_WIDTH, LEAF_WIDTH - 2 * HOLE_OFFSET, RIB_HEIGHT), z=LEAF_THICKNESS - RIB_HEIGHT)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_SIZE, angle=20)
s3d.soften(plate, INNER_FILLET_RADIUS, angle=20)