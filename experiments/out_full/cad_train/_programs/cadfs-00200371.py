import sand3d as s3d
LENGTH = 177.546
WIDTH = 104.521
POCKET_MARGIN_X = 6.096
POCKET_MARGIN_Y = 7.6835
POCKET_DEPTH = 12.7
BODY_DEPTH = 53.975
HOLE_RADIUS = 12.7
EDGE_RADIUS = 6.35
SEGMENTS = 64

pocket_length = LENGTH - 2 * POCKET_MARGIN_X
pocket_width = WIDTH - 2 * POCKET_MARGIN_Y
tray = s3d.box("Tray", LENGTH, WIDTH, BODY_DEPTH)
s3d.fillet(tray, EDGE_RADIUS, edges="all")
s3d.pocket(tray, s3d.rect(pocket_length, pocket_width), depth=POCKET_DEPTH, on=tray.face("top"))
s3d.hole(tray, 2 * HOLE_RADIUS, on=(0, 0))