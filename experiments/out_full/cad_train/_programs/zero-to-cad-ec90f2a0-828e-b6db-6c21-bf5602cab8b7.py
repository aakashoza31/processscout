import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 4.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 1.5
CHAMFER = 0.5
POCKET_DEPTH = 2.0
POCKET_MARGIN = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0

base = s3d.box("base", WIDTH, DEPTH, THICKNESS)
s3d.pocket(base, s3d.rect(WIDTH - 2 * POCKET_MARGIN, DEPTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y).move(y=0))
lip = s3d.extrude("lip", s3d.rect(WIDTH + 2 * LIP_THICKNESS, DEPTH + 2 * LIP_THICKNESS), LIP_HEIGHT, on=base.face("top"))
lip = s3d.hole(lip, 0.01, depth=LIP_HEIGHT)
s3d.join(base, lip)
s3d.chamfer(base, CHAMFER, angle=45)