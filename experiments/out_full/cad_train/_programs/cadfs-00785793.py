import sand3d as s3d

BODY_WIDTH = 30.0
BODY_HALF = BODY_WIDTH / 2.0
RECESS_DEPTH = 2.0
OUTER_SQUARE_HALF = 12.5
OUTER_SQUARE_INNER_HALF = 8.5
INNER_SQUARE_HALF = 5.5
INNER_SQUARE_INNER_HALF = 1.5

body = s3d.box("ParametricCube", BODY_WIDTH, BODY_WIDTH, BODY_WIDTH)

# Each face receives the two square grooves as frame-shaped pocket cuts.
def cut_frame(ob, outer_half, inner_half, face):
    outer = s3d.rect(2 * outer_half, 2 * outer_half)
    inner = s3d.rect(2 * inner_half, 2 * inner_half)
    tool = s3d.cut(s3d.extrude("frame_tool", outer, RECESS_DEPTH), s3d.extrude("frame_opening", inner, RECESS_DEPTH))
    s3d.cut(ob, s3d.at(tool, on=face))

faces = [
    s3d.Frame((0, 0, BODY_WIDTH), normal=(0, 0, -1)),
    s3d.Frame((0, 0, 0), normal=(0, 0, 1)),
    s3d.Frame((BODY_HALF, 0, BODY_HALF), normal=(-1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((-BODY_HALF, 0, BODY_HALF), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, BODY_HALF, BODY_HALF), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((0, -BODY_HALF, BODY_HALF), normal=(0, 1, 0), up=(0, 0, 1)),
]
for face in faces:
    cut_frame(body, OUTER_SQUARE_HALF, OUTER_SQUARE_INNER_HALF, face)
    cut_frame(body, INNER_SQUARE_HALF, INNER_SQUARE_INNER_HALF, face)