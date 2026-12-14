import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
CHAMFER = 1.0
HOLE_DIA = 4.0
HOLE_SPACING = 20.0
EDGE_OFFSET = 6.0
PIN_DIA = 6.0
RIB_WIDTH = 5.0
RIB_EXTRA = 2.0
RIB_OFFSET = 10.0

plate = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER), LEAF_THICKNESS)
rib = s3d.at(s3d.box("ReinforcingRib", RIB_WIDTH, LEAF_WIDTH - 2 * EDGE_OFFSET, RIB_EXTRA), x=RIB_OFFSET, z=LEAF_THICKNESS)
s3d.join(plate, rib)
hole_x = LEAF_LENGTH / 2 - EDGE_OFFSET - HOLE_DIA / 2
s3d.hole(plate, HOLE_DIA, on=[(-hole_x, 0), (0, 0), (hole_x, 0)])
pin_x = LEAF_LENGTH / 2 - EDGE_OFFSET - PIN_DIA / 2
s3d.hole(plate, PIN_DIA, on=(pin_x, 0))