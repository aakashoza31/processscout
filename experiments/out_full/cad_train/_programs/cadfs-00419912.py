import sand3d as s3d

OUTER_RADIUS = 133.35
INNER_RADIUS = 128.35
OVERALL_DEPTH = 20.32
CAVITY_DEPTH = 17.272
BOTTOM_THICKNESS = OVERALL_DEPTH - CAVITY_DEPTH

tray = s3d.cylinder("ParametricTray", OUTER_RADIUS * 2, OVERALL_DEPTH)
s3d.pocket(tray, s3d.circle(INNER_RADIUS * 2), depth=CAVITY_DEPTH, on=tray.face("top"))