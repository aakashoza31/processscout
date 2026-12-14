import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SKIN_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0
RIB_COUNT = 3
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COLS = 4
HOLE_ROWS = 3
CHAMFER_SIZE = 1.0

skin_top = PLATE_THICKNESS + SKIN_THICKNESS
rib_span = PLATE_WIDTH - 2 * RIB_SPACING
rib_pitch = RIB_SPACING + RIB_WIDTH
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), skin_top)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_span, chamfer=CHAMFER_SIZE), RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, rib_pitch), z=skin_top)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))