import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIM_HEIGHT = 4.0
INNER_MARGIN = 5.0
CENTRAL_HOLE_DIA = 12.0
CORNER_HOLE_DIA = 6.0
HOLE_OFFSET_X = (PLATE_LENGTH / 2) - 15.0
HOLE_OFFSET_Y = (PLATE_WIDTH / 2) - 15.0
CHAMFER_SIZE = 0.8
RIB_RADIUS = 3.0
RIB_HEIGHT = 4.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.at(plate, z=PLATE_THICKNESS / 2)
hole_depth = PLATE_THICKNESS + 2 * RIM_HEIGHT
top = s3d.Frame((0, 0, PLATE_THICKNESS + PLATE_THICKNESS / 2))
s3d.hole(plate, CENTRAL_HOLE_DIA, depth=hole_depth, on=top)
s3d.hole(plate, CORNER_HOLE_DIA, depth=hole_depth, on=s3d.grid(2, 2, HOLE_OFFSET_X, HOLE_OFFSET_Y, on=top))
ribs = s3d.at(s3d.cylinder("rib", 2 * RIB_RADIUS, RIB_HEIGHT), on=s3d.grid(2, 2, PLATE_LENGTH / 2, PLATE_WIDTH / 2))
s3d.join(plate, ribs)