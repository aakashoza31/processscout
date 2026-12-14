import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_HEX_RADIUS = 4.0
RIB_SPACING_X = 12.0
RIB_SPACING_Y = 12.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.polygon(6, RIB_HEX_RADIUS), RIB_HEIGHT)
rib_count_x = int((PLATE_LENGTH - 2 * RIB_HEX_RADIUS) // RIB_SPACING_X)
rib_count_y = int((PLATE_WIDTH - 2 * RIB_HEX_RADIUS) // RIB_SPACING_Y)
ribs = s3d.at(rib, on=s3d.grid(rib_count_x, rib_count_y, RIB_SPACING_X, RIB_SPACING_Y).move(x=-RIB_SPACING_X / 2, y=-2 * RIB_SPACING_Y / 3), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET), (HOLE_OFFSET, HOLE_OFFSET)])