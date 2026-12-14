import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 15
THICKNESS = 8
RIB_WIDTH = 4
RIB_HEIGHT = 6
RIB_COUNT = 8
HOLE_DIAMETER = 5
COUNTERSINK_DIAMETER = 9
COUNTERSINK_ANGLE = 82
CHAMFER_SIZE = 0.5
TAB_WIDTH = 12
TAB_HEIGHT = 6

part = s3d.extrude("Bracket", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(part, INNER_RADIUS * 2)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_RADIUS), z=THICKNESS)
s3d.join(part, ribs)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), y=OUTER_RADIUS + TAB_HEIGHT / 4, z=-THICKNESS / 2)
s3d.join(part, tab)
s3d.chamfer(part, CHAMFER_SIZE, edges="side", angle=1)
s3d.transform(part, y=-2.25, z=4)