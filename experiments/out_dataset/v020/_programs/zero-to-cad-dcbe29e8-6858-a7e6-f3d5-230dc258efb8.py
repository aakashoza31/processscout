import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
GROOVE_WIDTH = 20.0
GROOVE_DEPTH = 2.0
GROOVE_LENGTH = 60.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 12.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.slot(GROOVE_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
rib_extrude = PLATE_THICKNESS - GROOVE_DEPTH - 0.5
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, rib_extrude), on=[s3d.Frame((-20, 15, 0)), s3d.Frame((0, 15, 0)), s3d.Frame((20, 15, 0))])
s3d.join(plate, ribs)