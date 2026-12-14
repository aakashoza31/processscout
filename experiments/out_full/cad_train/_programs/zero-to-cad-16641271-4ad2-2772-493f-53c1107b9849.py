import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 2.0
OUTLET_DIAMETER = 12.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 10.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 8.0
RIB_LENGTH = 60.0

body = s3d.at(s3d.box("Body", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), z=BLOCK_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=30)
cavity = s3d.at(s3d.box("Interior", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT), z=BLOCK_HEIGHT - WALL_THICKNESS)
s3d.cut(body, cavity)
outlet = s3d.at(s3d.cylinder("OutletCut", OUTLET_DIAMETER, BLOCK_HEIGHT), x=BLOCK_LENGTH / 2 - BLOCK_HEIGHT / 2, z=BLOCK_HEIGHT, ry=90)
s3d.cut(body, outlet)
rib_y = s3d.at(s3d.box("RibY", RIB_THICKNESS, BLOCK_WIDTH - WALL_THICKNESS, RIB_LENGTH), y=WALL_THICKNESS / 2)
rib_x = s3d.at(s3d.box("RibX", BLOCK_LENGTH - WALL_THICKNESS, RIB_THICKNESS, RIB_LENGTH), x=WALL_THICKNESS / 2)
s3d.join(body, rib_y, rib_x)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-20, -10, 2 * BLOCK_HEIGHT)), s3d.Frame((20, -10, 2 * BLOCK_HEIGHT)), s3d.Frame((0, 15, 2 * BLOCK_HEIGHT))])