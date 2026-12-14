import sand3d as s3d

HALF_WIDTH = 38.1
WIDTH = 2 * HALF_WIDTH
DEPTH = 69.85
WALL_THICKNESS = 25.4
EDGE_RADIUS = 5.08
CAVITY_WIDTH = WIDTH - 2 * WALL_THICKNESS
CAVITY_DEPTH = DEPTH - WALL_THICKNESS

outer = s3d.extrude("Hollow rounded block", s3d.rect(WIDTH, WIDTH), DEPTH)
s3d.fillet(outer, EDGE_RADIUS, edges="all")
cavity = s3d.at(s3d.box("cavity", CAVITY_WIDTH, CAVITY_WIDTH, CAVITY_DEPTH), z=0)
s3d.cut(outer, cavity)