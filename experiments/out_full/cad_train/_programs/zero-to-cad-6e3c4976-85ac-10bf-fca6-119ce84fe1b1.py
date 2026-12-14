import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 45.0
HOLE_OFFSET = 30.0
RIB_MARGIN = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, COUNTERSINK_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rib_length = PLATE_LENGTH - 2 * RIB_MARGIN
rib1 = s3d.at(s3d.box("Rib horizontal", rib_length, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
rib2 = s3d.at(s3d.box("Rib vertical", RIB_WIDTH, rib_length, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib1, rib2)