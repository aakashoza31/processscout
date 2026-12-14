import sand3d as s3d
BACK_WIDTH = 80
BACK_HEIGHT = 30
DEPTH = 40
FRONT_WIDTH = 60
FRONT_HEIGHT = 30
RIB_OFFSET = 10
RIB_WIDTH = 5
RIB_THICKNESS = 6
CHAMFER = 1
HOLE_DIA = 8.5
HEAD_DIA = 13.5
HEAD_ANGLE = 90
HOLE_DEPTH = 12
HOLE_SPACING_X = 20
HOLE_SPACING_Z = 20
HOLE_COLS = 3
HOLE_ROWS = 2
BODY_Y_SHIFT = (DEPTH + RIB_THICKNESS) / 2
back_frame = s3d.Frame((0, BODY_Y_SHIFT, 15), normal=(0, 1, 0), up=(0, 0, 1))
front_frame = s3d.Frame((0, BODY_Y_SHIFT - DEPTH, 15), normal=(0, 1, 0), up=(0, 0, 1))
body = s3d.loft("WallMountBracket", s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=back_frame), s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=front_frame))
s3d.chamfer(body, CHAMFER)

def side_rib(x):
    rib = s3d.box("SideRib", RIB_WIDTH, RIB_THICKNESS, BACK_HEIGHT)
    return s3d.at(rib, x=x, y=BODY_Y_SHIFT - DEPTH - RIB_THICKNESS / 2, z=0)

ribs = [side_rib(-BACK_WIDTH / 2 + RIB_OFFSET), side_rib(BACK_WIDTH / 2 - RIB_OFFSET)]
s3d.join(body, ribs)
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Z, on=back_frame)
s3d.hole(body, HOLE_DIA, depth=HOLE_DEPTH, csk=(HEAD_DIA, HEAD_ANGLE), on=holes)