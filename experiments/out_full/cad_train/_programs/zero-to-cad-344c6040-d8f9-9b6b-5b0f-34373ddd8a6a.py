import sand3d as s3d
BASE_WIDTH = 60.0
BASE_DEPTH = 12.0
TAB_EXTENSION = 25.0
THICKNESS = 5.0
CHAMFER_DIST = 1.0
HOLE1_X = -15.0
HOLE2_X = 15.0
HOLE_DIAMETER = 3.5
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 4.0
RIB_WIDTH = 20.0
RIB_DEPTH = 8.0
RIB_HEIGHT = 2.0

FRONT_Y = (BASE_DEPTH + TAB_EXTENSION) / 2
PLATE_DEPTH = BASE_DEPTH + TAB_EXTENSION
plate = s3d.extrude("Part", s3d.rect(BASE_WIDTH, PLATE_DEPTH), THICKNESS)
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_DEPTH), depth=RIB_HEIGHT, on=s3d.Frame((0, -FRONT_Y, 0), normal=(0, 0, -1)))
front = s3d.Frame((0, FRONT_Y, THICKNESS/2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, on=[front.move(x=HOLE1_X), front.move(x=HOLE2_X)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))