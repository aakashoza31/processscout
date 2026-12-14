import sand3d as s3d

WIDTH = 70
THICKNESS = 10
BAR_HEIGHT = 30
NOTCH_WIDTH = 6
NOTCH_DEPTH = 11
LUG_WIDTH = 7
LUG_DEPTH = 7
LUG_HEIGHT = 4
HOLE_DIAMETER = 4
EDGE_BEVEL = 1.5

bar = s3d.extrude("bar", s3d.rect(WIDTH, THICKNESS), BAR_HEIGHT)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, THICKNESS + 2, NOTCH_DEPTH), x=0, z=BAR_HEIGHT - NOTCH_DEPTH)
s3d.cut(bar, notch)
s3d.chamfer(bar, EDGE_BEVEL, edges="top")
lug = s3d.at(s3d.box("lug", LUG_WIDTH, LUG_DEPTH, LUG_HEIGHT), x=14, z=BAR_HEIGHT)
s3d.join(bar, lug)
s3d.hole(bar, HOLE_DIAMETER, on=(-13, 0), depth=BAR_HEIGHT)