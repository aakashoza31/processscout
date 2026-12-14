import sand3d as s3d

EAR_SPACING = 20.1
EAR_RADIUS = 5.1
HOLE_RADIUS = 3.1
BODY_HALF_WIDTH = 21.2
BODY_FRONT_Y = -1.8
BODY_BACK_Y = -21.2
THICKNESS = 4.5
POCKET_HALF_WIDTH = 19.7
POCKET_FRONT_Y = -3.3
POCKET_BACK_Y = -19.7
POCKET_DEPTH = 3.5

body = s3d.extrude("Part", s3d.rect(2 * BODY_HALF_WIDTH, BODY_FRONT_Y - BODY_BACK_Y), THICKNESS)
body = s3d.at(body, y=(BODY_FRONT_Y + BODY_BACK_Y) / 2)
ears = s3d.at(s3d.cylinder("Ear", 2 * EAR_RADIUS, THICKNESS), on=[s3d.Frame((-EAR_SPACING, 0, 0)), s3d.Frame((EAR_SPACING, 0, 0))])
s3d.join(body, ears)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-EAR_SPACING, 0), (EAR_SPACING, 0)])
tray = s3d.extrude("Tray cutter", s3d.rect(2 * POCKET_HALF_WIDTH, POCKET_FRONT_Y - POCKET_BACK_Y), POCKET_DEPTH + 1)
tray = s3d.at(tray, y=(POCKET_FRONT_Y + POCKET_BACK_Y) / 2, z=THICKNESS - (POCKET_DEPTH + 1))
s3d.cut(body, tray)
s3d.chamfer(body, 0.15)