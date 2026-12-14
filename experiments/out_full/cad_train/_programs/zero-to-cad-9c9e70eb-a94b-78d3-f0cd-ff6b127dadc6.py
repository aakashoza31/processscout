import sand3d as s3d

PLATE_WIDTH = 65.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 6.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 10.0
PIVOT_RADIUS = 4.0
PIVOT_LENGTH = 30.0
CLEARANCE_DIAMETER = 2.5
CBORE_DIAMETER = 5.0
CBORE_HEAD_DIAMETER = 8.0
CBORE_DEPTH = 4.0
CHAMFER = 0.5
BOLT_HOLE_POSITION = 45.0

TAB_CENTER_X = PLATE_WIDTH / 2 + TAB_WIDTH / 2 - 6
BOLT_X = BOLT_HOLE_POSITION - 6
plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS), x=-6, y=7.5, z=4)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), PLATE_THICKNESS), x=TAB_CENTER_X, y=7.5, z=4)
s3d.join(plate, tab)
pivot = s3d.at(s3d.cylinder("pivot", 2 * PIVOT_RADIUS, PIVOT_LENGTH), x=TAB_CENTER_X, y=7.5, z=4, rx=90)
s3d.join(plate, pivot)
s3d.chamfer(plate, CHAMFER, edges="side")
s3d.hole(plate, CLEARANCE_DIAMETER, on=s3d.Frame((-6, 7.5, 7), (0, 1, 0)))
s3d.hole(plate, CBORE_DIAMETER, on=(BOLT_X, 7.5), cbore=(CBORE_HEAD_DIAMETER, CBORE_DEPTH))