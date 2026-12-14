import sand3d as s3d

COVER_OUTER_RADIUS = 40
COVER_LENGTH = 30
SHELL_THICKNESS = 2
SPINDLE_RADIUS = 15
INLET_RADIUS = 3
INLET_CENTER_Z = 10
TAB_WIDTH = 20
TAB_DEPTH = 10
TAB_HEIGHT = 15
TAB_HOLE_RADIUS = 2

body = s3d.cylinder("Cover", COVER_OUTER_RADIUS * 2, COVER_LENGTH)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), y=-(COVER_OUTER_RADIUS + TAB_DEPTH / 2), z=TAB_HEIGHT / 2)
s3d.join(body, tab)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (COVER_OUTER_RADIUS - SHELL_THICKNESS), COVER_LENGTH - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, TAB_HOLE_RADIUS * 2, on=s3d.Frame((0, -(COVER_OUTER_RADIUS + TAB_DEPTH / 2), TAB_HEIGHT), normal=(0, 1, 0)))
s3d.hole(body, SPINDLE_RADIUS * 2, on=(0, 0), depth=COVER_LENGTH)
s3d.hole(body, INLET_RADIUS * 2, on=s3d.Frame((0, 0, INLET_CENTER_Z), normal=(0, 1, 0)))