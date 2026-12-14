import sand3d as s3d
import math

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 30.0
PLATE_THICKNESS = 4.0
WALL_THICKNESS = 2.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 12.0
TONGUE_LENGTH = 30.0
TONGUE_WIDTH = 6.0
TONGUE_THICKNESS = 1.5
CLEARANCE_CHAMFER = 0.8
FILLET_RADIUS = 1.0

half_length = OVERALL_LENGTH / 2
half_width = OVERALL_WIDTH / 2
arc_center_offset = (half_width ** 2 - WALL_THICKNESS ** 2) / (2 * WALL_THICKNESS)
arc_radius = arc_center_offset + WALL_THICKNESS
right_center = half_length - arc_center_offset
arc_end = math.degrees(math.atan2(half_width, arc_center_offset))
outline = s3d.poly([
    (half_length, -half_width),
    s3d.arc(center=(right_center, 0), r=arc_radius, start=-arc_end, end=arc_end),
    (-half_length, half_width),
    s3d.arc(center=(-right_center, 0), r=arc_radius, start=180-arc_end, end=180+arc_end),
])
body = s3d.extrude("Body", outline, PLATE_THICKNESS)
s3d.fillet(body, FILLET_RADIUS, edges="side")
slot = s3d.poly([
    (-SLOT_LENGTH/2+CLEARANCE_CHAMFER, -SLOT_WIDTH/2),
    (SLOT_LENGTH/2-CLEARANCE_CHAMFER, -SLOT_WIDTH/2),
    (SLOT_LENGTH/2, -SLOT_WIDTH/2+CLEARANCE_CHAMFER),
    (SLOT_LENGTH/2, SLOT_WIDTH/2-CLEARANCE_CHAMFER),
    (SLOT_LENGTH/2-CLEARANCE_CHAMFER, SLOT_WIDTH/2),
    (-SLOT_LENGTH/2+CLEARANCE_CHAMFER, SLOT_WIDTH/2),
    (-SLOT_LENGTH/2, SLOT_WIDTH/2-CLEARANCE_CHAMFER),
    (-SLOT_LENGTH/2, -SLOT_WIDTH/2+CLEARANCE_CHAMFER),
])
s3d.cut(body, s3d.extrude("Slot cutter", slot, PLATE_THICKNESS))
tongue_x = OVERALL_LENGTH/2-WALL_THICKNESS/2
tongue = s3d.at(s3d.box("Tongue", TONGUE_THICKNESS, TONGUE_WIDTH, TONGUE_LENGTH), x=tongue_x)
s3d.join(body, tongue)