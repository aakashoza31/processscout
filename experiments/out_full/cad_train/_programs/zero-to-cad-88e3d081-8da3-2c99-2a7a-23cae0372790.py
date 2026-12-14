import sand3d as s3d

OUTER_WIDTH = 70
OUTER_DEPTH = 70
OUTER_HEIGHT = 30
INNER_WIDTH = 50
INNER_DEPTH = 50
SHELL_THICKNESS = 3
RELIEF_WIDTH = 10
RELIEF_DEPTH = 30
RELIEF_HEIGHT = 20
FILLET_RADIUS = 2

outer = s3d.at(s3d.box("outer profile", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT), x=3.75, y=3.75)
inner = s3d.at(s3d.box("offset profile", INNER_WIDTH, INNER_DEPTH, OUTER_HEIGHT), x=-13.75, y=-13.75)
cutter_depth = SHELL_THICKNESS + RELIEF_HEIGHT
cutter = s3d.at(s3d.box("relief cutter", cutter_depth, RELIEF_WIDTH, RELIEF_HEIGHT), x=27.25, y=11.25, z=OUTER_HEIGHT - RELIEF_HEIGHT / 2)
s3d.cut(outer, cutter)
s3d.fillet(outer, FILLET_RADIUS, edges="side")