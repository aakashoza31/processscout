import sand3d as s3d

OUTER_WIDTH = 152.4
OUTER_LENGTH = 228.6
BASE_THICKNESS = 5.08
RIM_WIDTH = 6.35
RIM_INNER_WIDTH = OUTER_WIDTH - 2 * RIM_WIDTH
RIM_INNER_LENGTH = 203.2
RIM_HEIGHT = 2.54
NOTCH_WIDTH = 7.62
NOTCH_HEIGHT = 2.54
NOTCH_DEPTH = 5.08
NOTCH_Z = 1.016
HOLE_RADIUS = 4.49
HOLE_Y = -107.71
HOLE_DEPTH = 1.27

plate = s3d.box("plate", OUTER_WIDTH, OUTER_LENGTH, BASE_THICKNESS)
rim_bottom = s3d.at(s3d.box("rim bottom", OUTER_WIDTH, OUTER_LENGTH - RIM_INNER_LENGTH, RIM_HEIGHT), y=-(OUTER_LENGTH / 2 + RIM_INNER_LENGTH / 2) / 2, z=BASE_THICKNESS)
rim_top = s3d.at(s3d.box("rim top", OUTER_WIDTH, OUTER_LENGTH - RIM_INNER_LENGTH, RIM_HEIGHT), y=(OUTER_LENGTH / 2 + RIM_INNER_LENGTH / 2) / 2, z=BASE_THICKNESS)
rim_left = s3d.at(s3d.box("rim left", OUTER_WIDTH - RIM_INNER_WIDTH, RIM_WIDTH, RIM_HEIGHT), x=-(OUTER_WIDTH / 2 + RIM_INNER_WIDTH / 2) / 2, z=BASE_THICKNESS)
rim_right = s3d.at(s3d.box("rim right", OUTER_WIDTH - RIM_INNER_WIDTH, RIM_WIDTH, RIM_HEIGHT), x=(OUTER_WIDTH / 2 + RIM_INNER_WIDTH / 2) / 2, z=BASE_THICKNESS)
s3d.join(plate, rim_bottom, rim_top, rim_left, rim_right)

notch_left = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), x=-28.26, y=-OUTER_LENGTH / 2 + NOTCH_DEPTH / 2, z=NOTCH_Z)
notch_right = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), x=-11.68, y=-OUTER_LENGTH / 2 + NOTCH_DEPTH / 2, z=NOTCH_Z)
s3d.cut(plate, notch_left, notch_right)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, HOLE_Y), depth=HOLE_DEPTH)
