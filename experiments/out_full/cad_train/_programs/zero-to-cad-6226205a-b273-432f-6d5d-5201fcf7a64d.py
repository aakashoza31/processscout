import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 40.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_DEPTH = 5.0
CENTRAL_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("base", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_DEPTH)
tab = s3d.chamfer(tab, CHAMFER_DISTANCE)
tab = s3d.at(tab, z=KNOB_HEIGHT)
s3d.join(base, tab)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)