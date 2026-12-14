import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 6.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 12.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 0.8
PIVOT_HOLE_DIAMETER = 4.0

clearance = LEAF_THICKNESS
cutter_depth = LEAF_THICKNESS + 2 * clearance
rib_count = int((LEAF_LENGTH - 2 * HOLE_OFFSET) // RIB_SPACING)
leaf = s3d.extrude("leaf", s3d.poly([(-LEAF_LENGTH/2 + CHAMFER_SIZE, -LEAF_WIDTH/2), (LEAF_LENGTH/2 - CHAMFER_SIZE, -LEAF_WIDTH/2), (LEAF_LENGTH/2, -LEAF_WIDTH/2 + CHAMFER_SIZE), (LEAF_LENGTH/2, LEAF_WIDTH/2 - CHAMFER_SIZE), (LEAF_LENGTH/2 - CHAMFER_SIZE, LEAF_WIDTH/2), (-LEAF_LENGTH/2 + CHAMFER_SIZE, LEAF_WIDTH/2), (-LEAF_LENGTH/2, LEAF_WIDTH/2 - CHAMFER_SIZE), (-LEAF_LENGTH/2, -LEAF_WIDTH/2 + CHAMFER_SIZE)]), LEAF_THICKNESS)
leaf = s3d.at(leaf, z=LEAF_THICKNESS)
cutout = s3d.extrude("cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), cutter_depth)
slot = s3d.extrude("slot", s3d.rect(LEAF_LENGTH + 2 * clearance, SLOT_WIDTH), cutter_depth)
s3d.cut(leaf, s3d.at(cutout, z=LEAF_THICKNESS/2 - clearance), s3d.at(slot, z=LEAF_THICKNESS/2 - clearance))
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.grid(2, 2, LEAF_LENGTH - 2 * HOLE_OFFSET, LEAF_WIDTH/2))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, LEAF_THICKNESS, LEAF_THICKNESS), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.join(leaf, ribs)