import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIDGE_OUTER_RADIUS = 25.0
RIDGE_INNER_RADIUS = 20.0
RIDGE_HEIGHT = 2.0
HOLE_DIAMETER = 4.0
HOLE_GRID_ROWS = 3
HOLE_GRID_COLS = 4
EDGE_CHAMFER = 0.8
RIB_WIDTH = 5.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 10.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS), z=RIB_THICKNESS)
ridge = s3d.extrude("ridge", s3d.circle(2 * RIDGE_OUTER_RADIUS), RIDGE_HEIGHT, on=plate.face("top"))
inner = s3d.at(s3d.cylinder("ridge_inner_cutter", 2 * RIDGE_INNER_RADIUS, RIDGE_HEIGHT + PLATE_THICKNESS + 3 * RIB_THICKNESS + RIDGE_HEIGHT + HOLE_DIAMETER), z=-HOLE_DIAMETER)
inner_copy = s3d.copy(inner)
s3d.cut(plate, inner)
s3d.cut(ridge, inner_copy)
s3d.join(plate, ridge)
vertical_rib = s3d.extrude("vertical_rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_OFFSET), PLATE_THICKNESS + RIB_THICKNESS)
horizontal_rib = s3d.extrude("horizontal_rib", s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET, RIB_WIDTH), PLATE_THICKNESS + RIB_THICKNESS)
s3d.join(plate, vertical_rib, horizontal_rib)
holes = s3d.grid(HOLE_GRID_COLS, HOLE_GRID_ROWS, (PLATE_WIDTH - 2 * HOLE_DIAMETER) / (HOLE_GRID_COLS - 1), (PLATE_LENGTH - 2 * HOLE_DIAMETER) / (HOLE_GRID_ROWS - 1))
s3d.hole(plate, HOLE_DIAMETER, on=holes)
