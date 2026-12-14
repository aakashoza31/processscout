import sand3d as s3d
OUTER_RADIUS = 25.94
INNER_RADIUS = 22.075
OVERALL_HEIGHT = 5.5
POCKET_DEPTH = 4.4
FLOOR_HEIGHT = OVERALL_HEIGHT - POCKET_DEPTH
SEGMENT_COUNT = 128
tray = s3d.extrude("Tray", s3d.circle(OUTER_RADIUS * 2), OVERALL_HEIGHT)
s3d.pocket(tray, s3d.circle(INNER_RADIUS * 2), depth=POCKET_DEPTH, on=tray.face("top"))