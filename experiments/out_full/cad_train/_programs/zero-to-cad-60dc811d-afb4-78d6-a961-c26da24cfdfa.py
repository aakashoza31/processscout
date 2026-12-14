import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 6.0
RIB_OFFSET = 5.0
RIB_OVERLAP = 0.5
CENTRAL_HOLE_DIAMETER = 12.0
CENTRAL_HOLE_DEPTH = 4.0
TAP_HOLE_DIAMETER = 5.0
TAP_HOLE_ROWS = 2
TAP_HOLE_COLS = 4
MARGIN_X = 15.0
MARGIN_Y = 15.0

rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
rib_extrusion = RIB_HEIGHT + RIB_OVERLAP
rib_center_y = PLATE_WIDTH / 2 + RIB_THICKNESS / 2
rib_base_z = PLATE_THICKNESS - RIB_OVERLAP

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", rib_length, RIB_THICKNESS, rib_extrusion), y=rib_center_y, z=rib_base_z)
rib_other = s3d.transform(s3d.copy(rib), mirror="y")
s3d.join(plate, rib, rib_other)
s3d.hole(plate, TAP_HOLE_DIAMETER, on=s3d.grid(TAP_HOLE_COLS, TAP_HOLE_ROWS, (PLATE_LENGTH - 2 * MARGIN_X) / (TAP_HOLE_COLS - 1), (PLATE_WIDTH - 2 * MARGIN_Y) / (TAP_HOLE_ROWS - 1)))