import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 12.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 6.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_RADIUS = 25.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 4.0
TAB_SETBACK = 5.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, chamfer=CHAMFER_SIZE), depth=POCKET_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(5, HOLE_RADIUS))
tabs = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=(PLATE_LENGTH - 2 * TAB_SETBACK) / 2, y=(PLATE_WIDTH - 2 * TAB_SETBACK) / 2, z=PLATE_THICKNESS)
s3d.join(plate, tabs, s3d.transform(s3d.copy(tabs), mirror="x"), s3d.transform(s3d.copy(tabs), mirror="y"), s3d.transform(s3d.copy(tabs), mirror="x"))