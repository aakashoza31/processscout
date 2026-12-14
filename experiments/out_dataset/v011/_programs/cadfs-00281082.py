import sand3d as s3d

BODY_WIDTH = 152.4
BODY_DEPTH = 127.0
BODY_HEIGHT = 127.0
NOTCH_WIDTH = 62.76
NOTCH_DEPTH = 76.2
NOTCH_FLOOR = 76.2
HOLE_X = 42.9
HOLE_Y = -25.4
HOLE_DIAMETER = 37.04
SLOT_WIDTH = 38.1
SLOT_DEPTH = 50.8
SLOT_FLOOR = 50.8

body = s3d.box("Part", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
main_recess = s3d.at(s3d.box("Main recess", NOTCH_WIDTH, NOTCH_DEPTH, BODY_HEIGHT - NOTCH_FLOOR + 1.0), x=44.82, y=-25.4, z=NOTCH_FLOOR)
s3d.cut(body, main_recess)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((HOLE_X, HOLE_Y, BODY_HEIGHT)))
inner_step = s3d.at(s3d.box("Inner step", SLOT_WIDTH, SLOT_DEPTH, BODY_HEIGHT - SLOT_FLOOR + 1.0), x=32.7, y=-38.1, z=SLOT_FLOOR)
s3d.cut(body, inner_step)