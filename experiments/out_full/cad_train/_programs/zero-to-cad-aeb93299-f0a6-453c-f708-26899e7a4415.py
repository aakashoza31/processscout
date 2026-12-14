import sand3d as s3d

WIDTH = 80.0
HEIGHT = 50.0
THICKNESS = 10.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
POCKET_OFFSET_X = 20.0
POCKET_OFFSET_Y = 10.0
POCKET_DEPTH = 8.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_CENTER_X = 0.0
SLOT_CENTER_Y = -15.0
HOLE_DIAMETER = 5.0
HEAD_DIAMETER = 9.0
HEAD_ANGLE = 90.0
CHAMFER_DIST = 1.0

base = s3d.extrude("WallMountBracket", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_DIST), THICKNESS)
pocket_center_x = POCKET_OFFSET_X + POCKET_WIDTH / 2 - WIDTH / 2
pocket_center_y = POCKET_OFFSET_Y + POCKET_HEIGHT / 2 - HEIGHT / 2
pocket = s3d.rect(POCKET_WIDTH, POCKET_HEIGHT)
s3d.pocket(base, pocket, depth=POCKET_DEPTH, on=s3d.Frame((pocket_center_x, pocket_center_y, THICKNESS)))
slot = s3d.rect(SLOT_WIDTH, SLOT_HEIGHT)
s3d.pocket(base, slot, depth=POCKET_DEPTH, on=s3d.Frame((SLOT_CENTER_X, SLOT_CENTER_Y, THICKNESS)))
s3d.hole(base, HOLE_DIAMETER, csk=(HEAD_DIAMETER, HEAD_ANGLE), on=s3d.grid(2, 1, WIDTH / 2).move(y=-HEIGHT / 4))