import sand3d as s3d

SQUARE_WIDTH = 40
SHOULDER_WIDTH = 55
TOTAL_LENGTH = 80
SHOULDER_LENGTH = 15
WALL_THICKNESS = 2
PIN_HOLE_DIAMETER = 8
CHAMFER_SIZE = 1.5
FILLET_RADIUS = 5
SLOT_WIDTH = 6
SLOT_LENGTH = 20

MAIN_BODY_LENGTH = TOTAL_LENGTH - SHOULDER_LENGTH
HALF_WIDTH = SQUARE_WIDTH / 2

body_profile = s3d.poly([
    (-HALF_WIDTH + CHAMFER_SIZE, -HALF_WIDTH),
    (HALF_WIDTH - CHAMFER_SIZE, -HALF_WIDTH),
    (HALF_WIDTH, -HALF_WIDTH + CHAMFER_SIZE),
    (HALF_WIDTH, HALF_WIDTH - CHAMFER_SIZE),
    (HALF_WIDTH - CHAMFER_SIZE, HALF_WIDTH),
    (-HALF_WIDTH + CHAMFER_SIZE, HALF_WIDTH),
    (-HALF_WIDTH, HALF_WIDTH - CHAMFER_SIZE),
    (-HALF_WIDTH, -HALF_WIDTH + CHAMFER_SIZE),
])
body = s3d.extrude("Body", body_profile, MAIN_BODY_LENGTH)
shoulder = s3d.extrude("Shoulder", s3d.rect(SHOULDER_WIDTH, SHOULDER_WIDTH), SHOULDER_LENGTH)
shoulder = s3d.at(shoulder, z=MAIN_BODY_LENGTH)
s3d.join(body, shoulder)
s3d.hole(body, PIN_HOLE_DIAMETER)
slot_center_offset = -SQUARE_WIDTH / 2 + WALL_THICKNESS + SLOT_WIDTH / 2
slot_center_z = MAIN_BODY_LENGTH / 2 + slot_center_offset
slot_cutter_depth = WALL_THICKNESS + WALL_THICKNESS
slot = s3d.box("slot", slot_cutter_depth, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=-SQUARE_WIDTH / 2 + WALL_THICKNESS / 2, z=slot_center_z)
s3d.cut(body, slot)