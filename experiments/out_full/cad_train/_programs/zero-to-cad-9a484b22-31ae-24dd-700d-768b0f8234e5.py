import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 25.0
WALL_THICKNESS = 5.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 3.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 3.0
GROOVE_ANGLE = 45.0
CHAMFER_SIZE = 0.5

body_height = KNOB_HEIGHT - RIB_HEIGHT
inner_radius = OUTER_RADIUS - WALL_THICKNESS
cavity_depth = KNOB_HEIGHT - SHAFT_HEIGHT
cutter_extra = CHAMFER_SIZE * 4
body = s3d.cylinder("Knob", OUTER_RADIUS * 2, body_height)
rim = s3d.at(s3d.cylinder("Rim", (OUTER_RADIUS + RIB_WIDTH) * 2, RIB_HEIGHT), z=body_height)
body = s3d.join(body, rim)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, cavity_depth + cutter_extra), z=KNOB_HEIGHT - cavity_depth - cutter_extra / 2)
body = s3d.cut(body, cavity)
shaft = s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT)
body = s3d.join(body, shaft)
groove = s3d.box("Groove", GROOVE_WIDTH, GROOVE_DEPTH, GROOVE_DEPTH + cutter_extra)
groove = s3d.at(groove, x=OUTER_RADIUS - WALL_THICKNESS / 2, z=KNOB_HEIGHT - GROOVE_DEPTH - cutter_extra / 2, rz=GROOVE_ANGLE)
body = s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_SIZE)