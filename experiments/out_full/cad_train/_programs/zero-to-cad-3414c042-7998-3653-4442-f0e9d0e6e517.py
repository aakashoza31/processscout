import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
RIB_DEPTH = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_GRID_MARGIN = 2.0
HOLE_GRID_X = OUTER_WIDTH - 2 * (WALL_THICKNESS + HOLE_GRID_MARGIN)
HOLE_GRID_Y = OUTER_DEPTH - 2 * (WALL_THICKNESS + HOLE_GRID_MARGIN)

body = s3d.box("Enclosed shell", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Shell cavity cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)

rib = s3d.at(s3d.box("Side rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=OUTER_WIDTH / 2 + RIB_DEPTH / 2, z=OUTER_HEIGHT / 2)
rib_opposite = s3d.transform(s3d.copy(rib), mirror="x")
rib_y = s3d.at(s3d.box("End rib", RIB_HEIGHT, RIB_WIDTH, RIB_DEPTH), y=OUTER_DEPTH / 2 + RIB_DEPTH / 2, z=OUTER_HEIGHT / 2)
rib_y_opposite = s3d.transform(s3d.copy(rib_y), mirror="y")
s3d.join(body, rib, rib_opposite, rib_y, rib_y_opposite)
s3d.chamfer(body, CHAMFER_DISTANCE)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_GRID_X, HOLE_GRID_Y))