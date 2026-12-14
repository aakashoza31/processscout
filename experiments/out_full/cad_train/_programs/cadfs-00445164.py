import sand3d as s3d

OUTER_WIDTH = 673.1
OUTER_LENGTH = 1498.6
OUTER_HEIGHT = 34.925
RIM_INSET = 25.4
RECESS_DEPTH = 6.35

tray = s3d.extrude("Tray", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), OUTER_HEIGHT)
s3d.pocket(tray, s3d.rect(OUTER_WIDTH - 2 * RIM_INSET, OUTER_LENGTH - 2 * RIM_INSET), depth=RECESS_DEPTH, on=tray.face("top"))