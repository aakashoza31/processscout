import sand3d as s3d
LENGTH = 152.4
WIDTH = 38.1
THICKNESS = 25.4
OUTER_RECESS_INNER_X = 41.275
MIDDLE_RECESS_HALF_X = 25.4
RECESS_DEPTH = 6.35
SIDE_RECESS_DEPTH = 12.7
HOLE_DIAMETER = 10.0838
HOLE_X = 33.3375
HOLE_Y = -9.525
CHAMFER_WIDTH = 1.5875
body = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
s3d.pocket(body, s3d.rect(LENGTH / 2 - OUTER_RECESS_INNER_X, WIDTH), depth=RECESS_DEPTH, on=body.face("top").move(x=-(LENGTH / 2 + OUTER_RECESS_INNER_X) / 2))
s3d.pocket(body, s3d.rect(2 * MIDDLE_RECESS_HALF_X, WIDTH), depth=RECESS_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.rect(LENGTH / 2 - OUTER_RECESS_INNER_X, WIDTH), depth=RECESS_DEPTH, on=body.face("top").move(x=(LENGTH / 2 + OUTER_RECESS_INNER_X) / 2))
s3d.pocket(body, s3d.rect(LENGTH, WIDTH / 2), depth=SIDE_RECESS_DEPTH, on=body.face("bottom").move(y=WIDTH / 4))
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_X, HOLE_Y, 0)), s3d.Frame((HOLE_X, HOLE_Y, 0))])
s3d.chamfer(body, CHAMFER_WIDTH, edges="side", angle=30)