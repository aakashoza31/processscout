import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 8.0
EDGE_CHAMFER = 2.0
CENTRAL_HOLE_DIAMETER = 30.0
BLIND_HOLE_DEPTH = 6.0
MARGIN = 10.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0

inner_width = PLATE_WIDTH - 2 * MARGIN
inner_height = PLATE_HEIGHT - 2 * MARGIN
vertical_rib_count = int((inner_width + RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
horizontal_rib_count = int((inner_height + RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
vertical_spacing = (inner_width - RIB_WIDTH) / (vertical_rib_count - 1)
horizontal_spacing = (inner_height - RIB_WIDTH) / (horizontal_rib_count - 1)

plate = s3d.extrude("Plate", s3d.poly([(-PLATE_WIDTH / 2 + EDGE_CHAMFER, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2 - EDGE_CHAMFER, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, -PLATE_HEIGHT / 2 + EDGE_CHAMFER), (PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - EDGE_CHAMFER), (PLATE_WIDTH / 2 - EDGE_CHAMFER, PLATE_HEIGHT / 2), (-PLATE_WIDTH / 2 + EDGE_CHAMFER, PLATE_HEIGHT / 2), (-PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - EDGE_CHAMFER), (-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2 + EDGE_CHAMFER)]), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
vertical_ribs = s3d.at(s3d.extrude("VerticalRib", s3d.rect(RIB_WIDTH, inner_height), RIB_THICKNESS), on=s3d.grid(vertical_rib_count, 1, vertical_spacing), z=PLATE_THICKNESS)
horizontal_ribs = s3d.at(s3d.extrude("HorizontalRib", s3d.rect(inner_width, RIB_WIDTH), RIB_THICKNESS), on=s3d.grid(1, horizontal_rib_count, 0, horizontal_spacing), z=PLATE_THICKNESS)
s3d.join(plate, vertical_ribs, horizontal_ribs)