import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 40.0
HEIGHT = 30.0
LOCK_NOTCH_WIDTH = 10.0
LOCK_NOTCH_DEPTH = 4.0
THREAD_DIAMETER = 30.0
HOLE_SPACING = 30.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
LIP_EXTRA = 2.0
LIP_HEIGHT = 2.0

body = s3d.cylinder("Body", OUTER_DIAMETER, HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", OUTER_DIAMETER + 2 * LOCK_NOTCH_WIDTH, LOCK_NOTCH_DEPTH), z=HEIGHT - LOCK_NOTCH_DEPTH)
s3d.join(body, flange)
s3d.hole(body, THREAD_DIAMETER, on=body.face("top"))
frames = s3d.grid(2, 1, HOLE_SPACING)
s3d.hole(body, HOLE_DIAMETER, on=frames, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
notch = s3d.at(s3d.box("Notch", LOCK_NOTCH_WIDTH, LOCK_NOTCH_DEPTH, LOCK_NOTCH_DEPTH + 2), y=HEIGHT / 2 - LOCK_NOTCH_DEPTH / 2, z=HEIGHT - LOCK_NOTCH_DEPTH)
s3d.cut(body, notch)
lip = s3d.at(s3d.cylinder("Lip", OUTER_DIAMETER + 2 * LIP_EXTRA, LIP_HEIGHT), z=HEIGHT)
s3d.join(body, lip)