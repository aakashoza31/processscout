import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 20.0
RAIL_HEIGHT = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 6.0
HOLES_PER_ROW = 3
HOLES_PER_COLUMN = 2
HOLE_SPACING_X = 5.0
HOLE_SPACING_Y = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = RAIL_LENGTH / 2
SLOT_DEPTH = 3.0

half_width = RAIL_WIDTH / 2
half_height = RAIL_HEIGHT / 2
half_rib_width = RIB_WIDTH / 2
rib_center_y = RAIL_HEIGHT / 2 + RIB_HEIGHT / 2
rib_outer_y = rib_center_y + RIB_HEIGHT / 2
centroid_y = (RIB_WIDTH * RIB_HEIGHT * rib_center_y) / (RAIL_WIDTH * RAIL_HEIGHT + RIB_WIDTH * RIB_HEIGHT) - RAIL_HEIGHT / 2
rail = s3d.extrude("Rail", s3d.poly([
    (half_width - CHAMFER_SIZE, half_height - RAIL_HEIGHT / 2), (half_rib_width, half_height - RAIL_HEIGHT / 2),
    (half_rib_width, rib_outer_y - RAIL_HEIGHT / 2), (-half_rib_width, rib_outer_y - RAIL_HEIGHT / 2),
    (-half_rib_width, half_height - RAIL_HEIGHT / 2), (-(half_width - CHAMFER_SIZE), half_height - RAIL_HEIGHT / 2),
    (-half_width, half_height - CHAMFER_SIZE - RAIL_HEIGHT / 2), (-half_width, -half_height + CHAMFER_SIZE - RAIL_HEIGHT / 2),
    (-(half_width - CHAMFER_SIZE), -half_height - RAIL_HEIGHT / 2), (half_width - CHAMFER_SIZE, -half_height - RAIL_HEIGHT / 2),
    (half_width, -half_height + CHAMFER_SIZE - RAIL_HEIGHT / 2), (half_width, half_height - CHAMFER_SIZE - RAIL_HEIGHT / 2)
]), RAIL_LENGTH)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_LENGTH), y=rib_outer_y - SLOT_DEPTH / 2 - RAIL_HEIGHT / 2, z=RAIL_LENGTH / 2)
s3d.cut(rail, slot)
end_grid = s3d.grid(HOLES_PER_ROW, HOLES_PER_COLUMN, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=centroid_y)
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=end_grid)
s3d.hole(rail, HOLE_DIAMETER, depth=HOLE_DEPTH, on=end_grid.move(z=RAIL_LENGTH))