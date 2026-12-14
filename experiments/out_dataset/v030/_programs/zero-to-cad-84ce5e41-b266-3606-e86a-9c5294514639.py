import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 8.0
BOLT_CIRCLE_DIA = 50.0
BOLT_HOLE_DIA = 4.0
BOLT_COUNT = 6
TAB_LENGTH = 25.0
TAB_WIDTH = 15.0
TAB_HOLE_DIA = 6.0
TAB_OVERLAP = 1.0
SOCKET_DIAMETER = 12.0
SOCKET_DEPTH = 5.0

flange = s3d.cylinder("Flange", OUTER_DIAMETER, THICKNESS)
tab = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, THICKNESS), x=OUTER_DIAMETER / 2.0 + TAB_LENGTH / 2.0 - TAB_OVERLAP / 2.0)
s3d.join(flange, tab)
s3d.hole(flange, BOLT_HOLE_DIA, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_DIA / 2.0))
s3d.hole(flange, TAB_HOLE_DIA, on=(OUTER_DIAMETER / 2.0 + TAB_LENGTH / 2.0 - TAB_OVERLAP / 2.0, 0))
s3d.pocket(flange, s3d.circle(SOCKET_DIAMETER), depth=SOCKET_DEPTH, on=flange.face("top"))