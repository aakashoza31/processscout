import sand3d as s3d

OUTER_HALF_X = 95.75
OUTER_HALF_Y = 62.75
INNER_HALF_X = 94.75
INNER_HALF_Y = 61.75
CORNER_RADIUS = 5.0
BASE_THICKNESS = 2.0
WALL_HEIGHT = 20.0

outer = s3d.rect(OUTER_HALF_X * 2, OUTER_HALF_Y * 2, r=CORNER_RADIUS)
inner = s3d.rect(INNER_HALF_X * 2, INNER_HALF_Y * 2, r=CORNER_RADIUS)
tray = s3d.extrude("Tray", outer, WALL_HEIGHT)
s3d.pocket(tray, inner, depth=WALL_HEIGHT - BASE_THICKNESS, on=tray.face("top"))