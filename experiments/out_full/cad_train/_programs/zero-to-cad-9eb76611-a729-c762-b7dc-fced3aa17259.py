import sand3d as s3d

OUTER_DIAMETER = 40.0
WALL_THICKNESS = 2.0
SHOULDER_DIAMETER = 60.0
BODY_LENGTH = 50.0
SHOULDER_LENGTH = 15.0
LATCH_WIDTH = 12.0
LATCH_THICKNESS = 2.0
LATCH_HEIGHT = 6.0
SET_SCREW_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
shoulder_radius = SHOULDER_DIAMETER / 2
total_length = BODY_LENGTH + SHOULDER_LENGTH
cutter_extra = WALL_THICKNESS * 2
inner_body_radius = outer_radius - WALL_THICKNESS
inner_shoulder_radius = shoulder_radius - WALL_THICKNESS
cavity_start = WALL_THICKNESS
cavity_end = total_length - WALL_THICKNESS
body_cavity_length = BODY_LENGTH - cavity_start
shoulder_cavity_length = cavity_end - BODY_LENGTH
cavity_center_body = cavity_start + body_cavity_length / 2
cavity_center_shoulder = BODY_LENGTH + shoulder_cavity_length / 2
hole_depth = WALL_THICKNESS + cutter_extra
hole_center_z = BODY_LENGTH * 0.25
latch_center_z = BODY_LENGTH * 0.12
latch_slot_width = LATCH_WIDTH * 0.4
latch_slot_thickness = LATCH_THICKNESS * 0.5
latch_slot_depth = LATCH_HEIGHT * 0.8
boolean_epsilon = 0.01

body = s3d.at(s3d.cylinder("Coupler", OUTER_DIAMETER, BODY_LENGTH), z=0)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_DIAMETER, SHOULDER_LENGTH), z=BODY_LENGTH)
s3d.join(body, shoulder)
body_void = s3d.at(s3d.cylinder("Body cavity", inner_body_radius * 2, body_cavity_length), z=cavity_start)
shoulder_void = s3d.at(s3d.cylinder("Shoulder cavity", inner_shoulder_radius * 2, shoulder_cavity_length), z=BODY_LENGTH)
s3d.cut(body, body_void, shoulder_void)

hole_frame = s3d.Frame((outer_radius - hole_depth / 2 + boolean_epsilon, 0, hole_center_z), (1, 0, 0), (0, 0, 1))
s3d.hole(body, SET_SCREW_DIAMETER, on=hole_frame, depth=hole_depth, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))

latch = s3d.at(s3d.box("Latch", LATCH_HEIGHT, LATCH_THICKNESS, LATCH_WIDTH), x=outer_radius + LATCH_HEIGHT / 2 - boolean_epsilon, y=0, z=latch_center_z - LATCH_WIDTH / 2)
s3d.join(body, latch)
slot = s3d.at(s3d.box("Latch recess", latch_slot_depth, latch_slot_thickness, latch_slot_width), x=outer_radius + LATCH_HEIGHT - latch_slot_depth / 2 - boolean_epsilon, y=0, z=latch_center_z - latch_slot_width / 2)
s3d.cut(body, slot)