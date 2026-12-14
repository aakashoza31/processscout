import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 45.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
FLANGE_RADIUS = 22.0
FLANGE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RING_RADIUS = 15.0
MOUNT_HOLE_COUNT = 4
GROOVE_RADIUS = 27.0
GROOVE_DEPTH = 3.0
GROOVE_Z = 30.0
CHAMFER_DISTANCE = 0.8

body = s3d.at(s3d.cylinder("body", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT - SHAFT_HEIGHT), z=SHAFT_HEIGHT)
shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT)
s3d.join(body, shaft)
flange = s3d.at(s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=KNOB_HEIGHT)
s3d.join(body, flange)
groove_outer = s3d.at(s3d.cylinder("groove_outer", (KNOB_OUTER_RADIUS + GROOVE_DEPTH) * 2, GROOVE_DEPTH), z=GROOVE_Z - GROOVE_DEPTH / 2)
groove_core = s3d.at(s3d.cylinder("groove_core", GROOVE_RADIUS * 2, GROOVE_DEPTH * 2), z=GROOVE_Z - GROOVE_DEPTH)
groove_tool = s3d.cut(groove_outer, groove_core)
s3d.cut(body, groove_tool)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=KNOB_HEIGHT + FLANGE_THICKNESS, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RING_RADIUS).move(z=KNOB_HEIGHT + FLANGE_THICKNESS))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=15.0)