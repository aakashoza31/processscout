import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 10.0
EXTRUDE_LENGTH = 30.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLES_PER_LEG = 3
POCKET_DEPTH = 5.0
POCKET_MARGIN = 4.0

part = s3d.extrude("L bracket", s3d.poly([(0, 0), (LEG_LENGTH, 0), (LEG_LENGTH, THICKNESS), (THICKNESS, THICKNESS), (THICKNESS, LEG_WIDTH)]), EXTRUDE_LENGTH)
s3d.chamfer(part, CHAMFER_DISTANCE)
s3d.pocket(part, s3d.rect(LEG_LENGTH - 2 * POCKET_MARGIN, THICKNESS - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=part.face("top").move(x=LEG_LENGTH / 2, y=THICKNESS / 2))
s3d.pocket(part, s3d.rect(THICKNESS - 2 * POCKET_MARGIN, LEG_WIDTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=part.face("top").move(x=THICKNESS / 2, y=LEG_WIDTH / 2))
s3d.hole(part, HOLE_DIAMETER, depth=THICKNESS, on=s3d.grid(HOLES_PER_LEG, 1, HOLE_SPACING).move(x=LEG_LENGTH / 2, y=THICKNESS / 2, z=THICKNESS / 2).turn(rx=90))
s3d.transform(part, x=-LEG_LENGTH / 2, y=-LEG_WIDTH / 2)