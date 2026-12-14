import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 40.0
BODY_THICKNESS = 12.0
WALL_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_CLEARANCE = 2.0
M10_DIAMETER = 10.5
M6_DIAMETER = 6.8
M6_OFFSET = 15.0
CHAMFER_DISTANCE = 0.8
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0

interior_length = OVERALL_LENGTH - 2 * WALL_THICKNESS
interior_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
rib_length = interior_length - 2 * RIB_CLEARANCE
rib_width = interior_width / 2 - RIB_CLEARANCE
rib_center_x = -interior_length / 2 + WALL_THICKNESS + RIB_CLEARANCE + rib_length / 2
cutter_height = 3 * BODY_THICKNESS

part = s3d.at(s3d.box("Clamp", OVERALL_LENGTH, OVERALL_WIDTH, BODY_THICKNESS), z=BODY_THICKNESS / 2)
s3d.cut(part, s3d.at(s3d.box("Cavity", interior_length, interior_width, cutter_height), z=BODY_THICKNESS / 2))
rib = s3d.at(s3d.box("Rib", rib_length, rib_width, BODY_THICKNESS), x=rib_center_x, z=BODY_THICKNESS)
s3d.hole(rib, M10_DIAMETER)
s3d.hole(rib, M6_DIAMETER, on=s3d.grid(2, 2, OVERALL_LENGTH - 2 * (WALL_THICKNESS + M6_OFFSET), OVERALL_WIDTH - 2 * (WALL_THICKNESS + M6_OFFSET)))
s3d.pocket(rib, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=BODY_THICKNESS / 2)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")