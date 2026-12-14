import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 20.0
EDGE_CLEARANCE = 5.0
RIB_WIDTH = 5.0
RIB_DEPTH = 3.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
rib_length = BASE_WIDTH - 2 * EDGE_CLEARANCE
available_length = BASE_LENGTH - 2 * EDGE_CLEARANCE
num_ribs = int(available_length // RIB_SPACING) + 1
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_DEPTH), on=s3d.grid(num_ribs, 1, RIB_SPACING), z=BASE_HEIGHT)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING), depth=BASE_HEIGHT + RIB_DEPTH)
s3d.chamfer(base, CHAMFER_DISTANCE)
