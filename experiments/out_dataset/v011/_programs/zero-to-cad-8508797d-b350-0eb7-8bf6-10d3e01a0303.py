import sand3d as s3d

OUTER_HEX_RADIUS = 30.0
OUTER_HEX_HEIGHT = 15.0
KNOB_BODY_RADIUS = 12.0
KNOB_BODY_HEIGHT = 10.0
THREAD_DIAMETER = 6.0
THREAD_LENGTH = 8.0
MOUNT_HOLE_DIAMETER = 4.0
CHAMFER_DIST = 1.0

base = s3d.extrude("hex_base", s3d.polygon(6, OUTER_HEX_RADIUS), OUTER_HEX_HEIGHT)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
body = s3d.at(s3d.cylinder("cylinder_body", 2 * KNOB_BODY_RADIUS, KNOB_BODY_HEIGHT), z=OUTER_HEX_HEIGHT)
insert = s3d.at(s3d.cylinder("thread_insert", THREAD_DIAMETER, THREAD_LENGTH), z=OUTER_HEX_HEIGHT + KNOB_BODY_HEIGHT)
s3d.join(base, body, insert)