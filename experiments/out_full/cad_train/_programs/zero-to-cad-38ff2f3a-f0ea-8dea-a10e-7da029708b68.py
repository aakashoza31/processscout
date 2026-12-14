import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_INSET = 5.0
FRAME_WIDTH = 8.0
FRAME_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer_frame_length = BASE_LENGTH - 2 * FRAME_INSET
outer_frame_width = BASE_WIDTH - 2 * FRAME_INSET
inner_frame_length = outer_frame_length - 2 * FRAME_WIDTH
inner_frame_width = outer_frame_width - 2 * FRAME_WIDTH
frame = s3d.at(s3d.box("frame", outer_frame_length, outer_frame_width, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
opening = s3d.at(s3d.box("opening", inner_frame_length, inner_frame_width, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, opening)
tab_center_x = BASE_LENGTH / 2 - FRAME_INSET - TAB_LENGTH / 2
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=tab_center_x, z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.join(base, tab)
s3d.hole(base, HOLE_DIAMETER, on=[(tab_center_x, 0)] + s3d.ring(6, HOLE_CIRCLE_RADIUS).move(x=tab_center_x))