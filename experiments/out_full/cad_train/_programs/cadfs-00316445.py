import sand3d as s3d

SIDE_LENGTH = 60
BASE_DEPTH = 20
GROOVE_WIDTH = 5
GROOVE_Y_TOP = 19.42
GROOVE_Y_BOTTOM = 14.42
GROOVE_DEPTH = 8
HOLE_RADIUS = 5
HOLE_DEPTH = 15
HOLE_SPACING = 15
HOLE_Y = -20
CHAMFER_WIDTH = 2

part = s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, BASE_DEPTH)
s3d.pocket(part, s3d.rect(SIDE_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=part.face("top").move(y=(GROOVE_Y_TOP + GROOVE_Y_BOTTOM) / 2))
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_Y))
s3d.chamfer(part, CHAMFER_WIDTH, edges="all")