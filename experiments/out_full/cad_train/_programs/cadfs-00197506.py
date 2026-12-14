import sand3d as s3d

BODY_LENGTH = 212.0
BODY_WIDTH = 113.4
BODY_HEIGHT = 49.3
RECESS_END = -87.0
RECESS_WIDTH = 55.1 * 2
RECESS_DEPTH = 25.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_X_PITCH = 150.0
HOLE_Z_PITCH = 22.5

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_HEIGHT)
recess = s3d.at(s3d.box("recess", BODY_LENGTH / 2 + RECESS_END, RECESS_WIDTH, RECESS_DEPTH), x=(-BODY_LENGTH / 2 + RECESS_END) / 2, z=BODY_HEIGHT - RECESS_DEPTH)
s3d.cut(body, recess)
side = s3d.Frame((0, -BODY_WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 2, HOLE_X_PITCH, HOLE_Z_PITCH, on=side).move(x=2.0, z=24.6)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)