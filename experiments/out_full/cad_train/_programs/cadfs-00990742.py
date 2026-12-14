import sand3d as s3d

HALF_WIDTH = 25.4
HALF_HEIGHT = 29.08
EXTRUDE_DEPTH = 19.558
CHAMFER_WIDTH = 5.08

part = s3d.box("Part", 4 * HALF_WIDTH, 2 * HALF_HEIGHT, 2 * EXTRUDE_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="all")