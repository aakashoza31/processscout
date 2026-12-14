import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 20.0
VENT_CIRCLE_DIA = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
RIB_MARGIN = 5.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
EDGE_CHAMFER = 1.0

plate = s3d.box("base_plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
plate = s3d.cut(plate, s3d.at(s3d.box("vent_cutter", VENT_WIDTH, VENT_HEIGHT, PLATE_THICKNESS + RIB_HEIGHT), z=PLATE_THICKNESS / 2 - RIB_HEIGHT / 2))
rib_length_x = PLATE_WIDTH - 2 * RIB_MARGIN
rib_length_y = PLATE_HEIGHT - 2 * RIB_MARGIN
rows = int((PLATE_HEIGHT - 2 * RIB_MARGIN) // RIB_SPACING) + 1
cols = int((PLATE_WIDTH - 2 * RIB_MARGIN) // RIB_SPACING) + 1
horizontal = s3d.at(s3d.box("horizontal_rib", rib_length_x, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, rows, 0, RIB_SPACING).move(y=-1), z=PLATE_THICKNESS)
vertical = s3d.at(s3d.box("vertical_rib", RIB_THICKNESS, rib_length_y, RIB_HEIGHT), on=s3d.grid(cols, 1, RIB_SPACING).move(x=-5), z=PLATE_THICKNESS)
plate = s3d.join(plate, horizontal, vertical)
holes = s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_HEIGHT - 2 * HOLE_OFFSET)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + RIB_HEIGHT + 2 * EDGE_CHAMFER, on=holes)
s3d.chamfer(plate, EDGE_CHAMFER)