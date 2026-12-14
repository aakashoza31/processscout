import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 28.0
HOLE_DIAMETER = 19.0
OUTER_RADIUS = 10.5
PLATE_COUNT = 3
PLATE_SPACING = 30.0
FIRST_DEPTH = 38.0
MIDDLE_DEPTH = 23.0
LAST_DEPTH = 8.0
FIRST_HOLE_DEPTH = 36.0
MIDDLE_HOLE_DEPTH = 21.0
LAST_HOLE_DEPTH = 6.0

first = s3d.extrude("mesh", s3d.rect(PLATE_WIDTH, FIRST_DEPTH), PLATE_HEIGHT)
first = s3d.at(first, x=-PLATE_SPACING, y=19.0 - FIRST_DEPTH / 2.0)
s3d.hole(first, HOLE_DIAMETER, depth=FIRST_HOLE_DEPTH, on=s3d.Frame((-PLATE_SPACING, 19.0, PLATE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
middle = s3d.extrude("middle", s3d.rect(PLATE_WIDTH, MIDDLE_DEPTH), PLATE_HEIGHT)
middle = s3d.at(middle, y=19.0 - MIDDLE_DEPTH / 2.0)
s3d.hole(middle, HOLE_DIAMETER, depth=MIDDLE_HOLE_DEPTH, on=s3d.Frame((0, 19.0, PLATE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
last = s3d.extrude("last", s3d.rect(PLATE_WIDTH, LAST_DEPTH), PLATE_HEIGHT)
last = s3d.at(last, x=PLATE_SPACING, y=19.0 - LAST_DEPTH / 2.0)
s3d.hole(last, HOLE_DIAMETER, depth=LAST_HOLE_DEPTH, on=s3d.Frame((PLATE_SPACING, 19.0, PLATE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.join(first, middle, last)
s3d.transform(first, x=0, y=-19.0, z=0)