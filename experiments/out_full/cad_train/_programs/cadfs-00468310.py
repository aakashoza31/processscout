import sand3d as s3d

HALF_WIDTH = 25.4
WIDTH = 2 * HALF_WIDTH
DEPTH = 63.5
CHAMFER_WIDTH = 5.08

body = s3d.box("Chamfered block", WIDTH, WIDTH, DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="all")