import sand3d as s3d
PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
SLOT_LENGTH = 30
SLOT_WIDTH = 6
SLOT_SPACING = 20
SLOT_OFFSET = 12
NUM_SLOTS = 3
HOLE_DIAMETER = 5
EDGE_CHAMFER = 1
RIB_LENGTH = PLATE_LENGTH - 2 * EDGE_CHAMFER - 4
RIB_WIDTH = 10
RIB_HEIGHT = 3
RIB_OVERLAP = EDGE_CHAMFER / 1000
CUTTER_DEPTH = PLATE_THICKNESS + 2 * EDGE_CHAMFER
CUTTER_BOTTOM = -EDGE_CHAMFER
base = s3d.box("finished_part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="all")
slots = s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_DEPTH)
s3d.cut(base, s3d.at(slots, x=-PLATE_LENGTH / 2 + SLOT_SPACING, y=SLOT_OFFSET, z=CUTTER_BOTTOM), s3d.at(s3d.copy(slots), x=-PLATE_LENGTH / 2 + 2 * SLOT_SPACING, y=-SLOT_OFFSET, z=CUTTER_BOTTOM), s3d.at(s3d.copy(slots), x=-PLATE_LENGTH / 2 + 3 * SLOT_SPACING, y=SLOT_OFFSET, z=CUTTER_BOTTOM))
half_len = PLATE_LENGTH / 2 - EDGE_CHAMFER - HOLE_DIAMETER / 2
half_wid = PLATE_WIDTH / 2 - EDGE_CHAMFER - HOLE_DIAMETER / 2
s3d.hole(base, HOLE_DIAMETER, on=[(-half_len, -half_wid), (-half_len, half_wid), (half_len, -half_wid), (half_len, half_wid), (0, -half_wid), (0, half_wid)])
rib_depth = RIB_HEIGHT + RIB_OVERLAP
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), rib_depth)
rib = s3d.at(rib, z=PLATE_THICKNESS - RIB_OVERLAP)
rib_a = s3d.at(s3d.copy(rib), y=PLATE_WIDTH / 4)
rib_b = s3d.at(s3d.copy(rib), y=-PLATE_WIDTH / 4)
s3d.delete(rib)
s3d.join(base, rib_a, rib_b)