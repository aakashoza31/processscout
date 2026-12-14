import sand3d as s3d

RADIUS = 11.51
DEPTH = 25
CHAMFER_WIDTH = 7

body = s3d.revolve("Chamfered cylinder", [(0, 0), (RADIUS, 0), (RADIUS, DEPTH - CHAMFER_WIDTH), (RADIUS - CHAMFER_WIDTH, DEPTH), (0, DEPTH)])