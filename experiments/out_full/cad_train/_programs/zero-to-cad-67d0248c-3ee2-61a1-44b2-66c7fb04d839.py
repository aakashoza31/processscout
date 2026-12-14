import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
BODY_HEIGHT = 20.0
WALL_THICKNESS = 3.0
NOTCH_WIDTH = 30.0
NOTCH_DEPTH = 15.0
TOP_CHAMFER = 1.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_CBORE_DIA = 12.0
COUNTERBORE_DEPTH = 4.0
SIDE_HOLE_DIA = 4.0
SIDE_HOLE_DEPTH = 8.0
SIDE_HOLE_SPACING = 20.0
SIDE_HOLE_COUNT = 2
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 8.0

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, BODY_HEIGHT)
notch = s3d.at(s3d.extrude("Notch cutter", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), BODY_HEIGHT), y=-(OUTER_DEPTH - NOTCH_DEPTH) / 2)
s3d.cut(body, notch)
s3d.hole(body, COUNTERBORE_DIA, cbore=(COUNTERBORE_CBORE_DIA, COUNTERBORE_DEPTH))
right_face = s3d.Frame((OUTER_WIDTH / 2, 0, BODY_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1))
left_face = s3d.Frame((-OUTER_WIDTH / 2, 0, BODY_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, SIDE_HOLE_DIA, depth=SIDE_HOLE_DEPTH, on=s3d.grid(SIDE_HOLE_COUNT, 1, SIDE_HOLE_SPACING, on=right_face))
s3d.hole(body, SIDE_HOLE_DIA, depth=SIDE_HOLE_DEPTH, on=s3d.grid(SIDE_HOLE_COUNT, 1, SIDE_HOLE_SPACING, on=left_face))
s3d.chamfer(body, TOP_CHAMFER, edges="top")