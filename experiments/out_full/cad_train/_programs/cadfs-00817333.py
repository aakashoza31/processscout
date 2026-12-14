import sand3d as s3d

HALF_LENGTH = 152.4
HALF_WIDTH = 25.4
EXTENSION_LENGTH = 50.8
HEIGHT = 88.9
OFFSET = 25.4
NOTCH_Y = -6.35
NOTCH_DEPTH = 12.7
NOTCH_WIDTH = 19.05
GROOVE_Y = 11.93
GROOVE_HALF_LENGTH = 165.87

body = s3d.extrude("Body", s3d.poly([
    (-HALF_LENGTH - EXTENSION_LENGTH, HALF_WIDTH),
    (-HALF_LENGTH, HALF_WIDTH),
    (HALF_LENGTH, HALF_WIDTH),
    (HALF_LENGTH + EXTENSION_LENGTH, HALF_WIDTH),
    (HALF_LENGTH, -HALF_WIDTH),
    (-HALF_LENGTH, -HALF_WIDTH),
]), HEIGHT)
right_trim = s3d.at(s3d.extrude("RightTrim", s3d.poly([
    (HALF_LENGTH, -HALF_WIDTH),
    (HALF_LENGTH + NOTCH_WIDTH, NOTCH_Y),
    (HALF_LENGTH, NOTCH_Y),
]), NOTCH_DEPTH), z=OFFSET)
left_trim = s3d.at(s3d.extrude("LeftTrim", s3d.poly([
    (-HALF_LENGTH, -HALF_WIDTH),
    (-HALF_LENGTH, NOTCH_Y),
    (-HALF_LENGTH - NOTCH_WIDTH, NOTCH_Y),
]), NOTCH_DEPTH), z=OFFSET)
groove = s3d.at(s3d.extrude("Groove", s3d.poly([
    (-GROOVE_HALF_LENGTH, GROOVE_Y),
    (GROOVE_HALF_LENGTH, GROOVE_Y),
    (GROOVE_HALF_LENGTH, HALF_WIDTH + 1),
    (-GROOVE_HALF_LENGTH, HALF_WIDTH + 1),
]), NOTCH_DEPTH), z=0)
s3d.cut(body, right_trim, left_trim, groove)