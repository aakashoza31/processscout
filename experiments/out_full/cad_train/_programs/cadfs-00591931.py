import sand3d as s3d
LENGTH = 139.7
WIDTH = 38.1
OUTER_RADIUS = 8.89
WALL = 2.54
THICKNESS = 5.08
POCKET_DEPTH = 2.54
tray = s3d.extrude("Tray", s3d.rect(LENGTH, WIDTH, r=OUTER_RADIUS), THICKNESS)
tray = s3d.at(tray, z=0)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL, r=OUTER_RADIUS - WALL), depth=POCKET_DEPTH, on=tray.face("top"))