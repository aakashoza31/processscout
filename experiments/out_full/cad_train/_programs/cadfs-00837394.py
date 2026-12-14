import sand3d as s3d

OUTER_SIDE = 130.0
INNER_SIDE = 120.0
BASE_OFFSET = 25.4
EXTRUSION_DEPTH = 15.0
CAVITY_DEPTH = 5.0

tray = s3d.extrude("Tray", s3d.rect(OUTER_SIDE, OUTER_SIDE), EXTRUSION_DEPTH)
s3d.pocket(tray, s3d.rect(INNER_SIDE, INNER_SIDE), depth=CAVITY_DEPTH, on=tray.face("top"))