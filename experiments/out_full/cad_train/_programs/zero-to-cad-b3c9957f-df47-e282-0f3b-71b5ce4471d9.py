import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_WIDTH = 10.0
FRAME_HEIGHT = 12.0
FILLET_RADIUS = 2.0
SCREW_HOLE_DIA = 4.2
SCREW_HOLE_COUNT = 6
SCREW_HOLE_SPACING = 12.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 10.0
POCKET_OFFSET = BASE_THICKNESS / 2

part = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
strip_length = BASE_LENGTH / 2 + FRAME_WIDTH
strip_x = (-BASE_LENGTH / 2 + FRAME_WIDTH + BASE_LENGTH / 2) / 2
strip_y = -BASE_WIDTH / 2 + FRAME_WIDTH / 2
strip = s3d.at(s3d.box("strip", strip_length, FRAME_WIDTH, FRAME_HEIGHT), x=strip_x, y=strip_y, z=BASE_THICKNESS)
s3d.join(part, strip)
s3d.fillet(part, FILLET_RADIUS, edges="side")
hole_y = -BASE_WIDTH / 2 + FRAME_WIDTH / 2
holes = s3d.grid(SCREW_HOLE_COUNT, 1, SCREW_HOLE_SPACING).move(y=hole_y)
s3d.hole(part, SCREW_HOLE_DIA, on=holes)
pocket_cutter_depth = POCKET_DEPTH + POCKET_OFFSET
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, pocket_cutter_depth), z=-POCKET_OFFSET)
s3d.cut(part, pocket)