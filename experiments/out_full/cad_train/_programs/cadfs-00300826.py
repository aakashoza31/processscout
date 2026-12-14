import sand3d as s3d

PANEL_WIDTH = 1695
PANEL_HEIGHT = 980
PANEL_THICKNESS = 40
NOTCH_WIDTH = 40
NOTCH_HEIGHT = 75
NOTCH_DEPTH = 50
HOLE_RADIUS = 50
HOLE_OFFSET_LEFT = 140.8
HOLE_OFFSET_RIGHT = 1551.46
HOLE_OFFSET_FROM_TOP = 82.49

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
notch = s3d.box("Corner relief", NOTCH_WIDTH, NOTCH_HEIGHT, NOTCH_DEPTH)
notches = [s3d.Frame((-832.5, 452.5, 20)), s3d.Frame((832.5, 452.5, 20)), s3d.Frame((-832.5, -452.5, 20)), s3d.Frame((832.5, -452.5, 20))]
notch_copies = s3d.at(notch, on=notches)
s3d.cut(panel, notch_copies)
s3d.hole(panel, HOLE_RADIUS * 2, on=[s3d.Frame((HOLE_OFFSET_LEFT - PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - HOLE_OFFSET_FROM_TOP, 0)), s3d.Frame((HOLE_OFFSET_RIGHT - PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 85.07, 0))])