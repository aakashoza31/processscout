import sand3d as s3d

BASE_X = 80.0
BASE_Y = 60.0
BASE_Z = 5.0
BASE_CHAMFER = 0.5
BORDER_HEIGHT = 8.0
BORDER_OUTER_X = 35.0
BORDER_OUTER_Y = 25.0
BORDER_INNER_X = 30.0
BORDER_INNER_Y = 20.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 4.0
HOLE_SPACING = 12.0
TAP_DIAMETER = 4.0
TAP_DEPTH = 4.0
CSK_ANGLE = 82.0
CORNER_HOLE_DIA = 3.0
CORNER_HOLE_OFFSET = 5.0
SMALL_CHAMFER = 0.3

base = s3d.extrude("base", s3d.rect(BASE_X, BASE_Y, chamfer=BASE_CHAMFER), BASE_Z)
outer = s3d.at(s3d.extrude("outer border", s3d.ellipse(BORDER_OUTER_X * 2, BORDER_OUTER_Y * 2), BORDER_HEIGHT), z=BASE_Z)
s3d.join(base, outer)
s3d.cut(base, s3d.at(s3d.extrude("inner opening", s3d.ellipse(BORDER_INNER_X * 2, BORDER_INNER_Y * 2), BORDER_HEIGHT), z=BASE_Z))
s3d.cut(base, s3d.extrude("square opening", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), BASE_Z))
s3d.hole(base, CORNER_HOLE_DIA, on=s3d.grid(2, 2, BASE_X - 2 * CORNER_HOLE_OFFSET, BASE_Y - 2 * CORNER_HOLE_OFFSET))