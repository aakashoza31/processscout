import sand3d as s3d

THICKNESS = 1.0
INNER_RADIUS = 10.0
MAIN_RADIUS = 30.0
RIB_OUTER_RADIUS = 35.0
CENTRAL_HOLE_DIAMETER = 5.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 10.0
CHAMFER = 0.2

plate = s3d.extrude("Annular plate", s3d.circle(2 * RIB_OUTER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
slot_center_x = (MAIN_RADIUS + RIB_OUTER_RADIUS) / 2
slot_profile = s3d.poly([
    (slot_center_x - SLOT_WIDTH / 2 + CHAMFER, -SLOT_LENGTH / 2),
    (slot_center_x + SLOT_WIDTH / 2 - CHAMFER, -SLOT_LENGTH / 2),
    (slot_center_x + SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + CHAMFER),
    (slot_center_x + SLOT_WIDTH / 2, SLOT_LENGTH / 2 - CHAMFER),
    (slot_center_x + SLOT_WIDTH / 2 - CHAMFER, SLOT_LENGTH / 2),
    (slot_center_x - SLOT_WIDTH / 2 + CHAMFER, SLOT_LENGTH / 2),
    (slot_center_x - SLOT_WIDTH / 2, SLOT_LENGTH / 2 - CHAMFER),
    (slot_center_x - SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + CHAMFER),
])
s3d.cut(plate, s3d.extrude("Slot cutter", slot_profile, THICKNESS))