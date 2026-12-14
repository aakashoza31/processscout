import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
HOLE_GRID_ROWS = 4
HOLE_GRID_COLS = 6
HOLE_MARGIN_X = 10.0
HOLE_MARGIN_Y = 10.0
HOLE_DEPTH = 3.0
CHAMFER_SIZE = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ribs = s3d.box("longitudinal rib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT)
ribs = s3d.at(ribs, z=PLATE_THICKNESS)
plate = s3d.join(plate, ribs)
upper_rib = s3d.box("transverse rib", PLATE_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
upper_rib = s3d.at(upper_rib, z=PLATE_THICKNESS + RIB_HEIGHT)
plate = s3d.join(plate, upper_rib)
s3d.chamfer(plate, CHAMFER_SIZE)