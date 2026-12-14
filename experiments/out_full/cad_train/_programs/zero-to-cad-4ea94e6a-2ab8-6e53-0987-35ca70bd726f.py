import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
EDGE_CLEARANCE = 6.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
NUM_RIBS = 3
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
TAB_LENGTH = 30.0
TAB_WIDTH = 20.0

hole_x = BASE_LENGTH / 2 - EDGE_CLEARANCE - HOLE_OFFSET
hole_y = BASE_WIDTH / 2 - EDGE_CLEARANCE - HOLE_OFFSET
rib_spacing = (BASE_WIDTH - 2 * EDGE_CLEARANCE - NUM_RIBS * RIB_WIDTH) / (NUM_RIBS - 1)
rib_length = BASE_LENGTH - 2 * EDGE_CLEARANCE

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, HOLE_DIAMETER, on=[(-hole_x, -hole_y), (hole_x, -hole_y), (-hole_x, hole_y), (hole_x, hole_y)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(NUM_RIBS, 1, rib_spacing), z=BASE_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, BASE_THICKNESS), y=BASE_WIDTH / 2 + TAB_WIDTH / 2)
s3d.fillet(tab, FILLET_RADIUS, edges="top")
s3d.join(base, ribs, tab)