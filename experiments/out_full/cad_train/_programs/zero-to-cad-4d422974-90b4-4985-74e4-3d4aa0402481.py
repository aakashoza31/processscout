import sand3d as s3d

PLATE_WIDTH = 60
PLATE_HEIGHT = 40
PLATE_THICKNESS = 10
CHAMFER_SIZE = 2
RIB_WIDTH = 12
RIB_HEIGHT = 4
MARGIN = 10
HOLE_DIAMETER = 4
HOLE_DEPTH = PLATE_THICKNESS - 2

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
row_spacing = (PLATE_HEIGHT - 2 * MARGIN) / 2
hole_x_offset = RIB_WIDTH / 2 + MARGIN / 2
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-hole_x_offset, -row_spacing), (-hole_x_offset, 0), (-hole_x_offset, row_spacing), (hole_x_offset, -row_spacing), (hole_x_offset, 0), (hole_x_offset, row_spacing)])
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=45)