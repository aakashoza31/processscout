import sand3d as s3d

OUTER_DIAMETER = 80.0
SHAFT_DIAMETER = 20.0
TOTAL_THICKNESS = 12.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 2.5
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - GROOVE_WIDTH
slot_length = outer_radius - SHAFT_DIAMETER / 2 - GROOVE_WIDTH / 2
slot_center_offset = (SHAFT_DIAMETER / 2 + outer_radius) / 2

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, GROOVE_DEPTH)
s3d.hole(pulley, inner_radius * 2)
slot = s3d.box("slot", slot_length, SLOT_WIDTH, GROOVE_DEPTH + 2 * CHAMFER_SIZE)
slot = s3d.at(slot, x=slot_center_offset, z=GROOVE_DEPTH / 2)
slot_other = s3d.at(s3d.copy(slot), x=-slot_center_offset)
s3d.cut(pulley, slot, slot_other)
s3d.chamfer(pulley, CHAMFER_SIZE, edges="top", angle=45)