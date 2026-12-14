import sand3d as s3d
OUTER_LENGTH = 127.0
OUTER_WIDTH = 38.10
HEIGHT = 19.05
POCKET_LENGTH = 116.01
POCKET_WIDTH = 24.57
POCKET_DEPTH = 14.732

tray = s3d.extrude("Tray", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), HEIGHT)
s3d.pocket(tray, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=tray.face("top"))