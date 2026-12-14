import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
EDGE_FILLET = 2.0
RIM_HEIGHT = 8.0
RIM_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 4.0
GRID_ROWS = 4
GRID_COLS = 5
GRID_SPACING_X = 12.0
GRID_SPACING_Y = 12.0
STAGGER_OFFSET = 6.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
long_rim = s3d.extrude("long rim", s3d.rect(BASE_LENGTH - RIM_THICKNESS, RIM_THICKNESS), RIM_HEIGHT)
long_rim = s3d.at(long_rim, z=BASE_THICKNESS)
s3d.chamfer(long_rim, CHAMFER_SIZE, edges="top")
cross_rim = s3d.extrude("cross rim", s3d.rect(RIM_THICKNESS, BASE_WIDTH), RIM_HEIGHT)
cross_rim = s3d.at(cross_rim, z=BASE_THICKNESS)
s3d.chamfer(cross_rim, CHAMFER_SIZE, edges="top")
s3d.join(base, long_rim, cross_rim)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(1, 4, 0, GRID_SPACING_Y).move(z=BASE_THICKNESS + RIM_HEIGHT))