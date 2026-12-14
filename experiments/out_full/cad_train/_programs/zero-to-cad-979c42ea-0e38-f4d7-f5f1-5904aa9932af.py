import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 7.0
PERIPHERAL_GROOVE_WIDTH = 4.0
PERIPHERAL_GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_COUNT = 4

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom", angle=30)
slot_depth = THICKNESS
slot_clearance = CHAMFER_DISTANCE
cutter_depth = slot_depth + slot_clearance
cutter_center_offset = OUTER_DIAMETER / 2 - slot_depth / 2 + slot_clearance / 2
slot = s3d.box("Side slot", cutter_depth, SLOT_WIDTH, THICKNESS + slot_clearance)
slot = s3d.at(slot, x=cutter_center_offset, z=(THICKNESS - (THICKNESS + slot_clearance)) / 2)
s3d.cut(base, slot, s3d.transform(s3d.copy(slot), mirror="x"))
groove_outer_radius = OUTER_DIAMETER / 2 - PERIPHERAL_GROOVE_WIDTH
groove_inner_radius = groove_outer_radius - PERIPHERAL_GROOVE_DEPTH
groove = s3d.tube("Groove cutter", groove_outer_radius * 2, groove_inner_radius * 2, PERIPHERAL_GROOVE_DEPTH)
groove = s3d.at(groove, z=THICKNESS - PERIPHERAL_GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
