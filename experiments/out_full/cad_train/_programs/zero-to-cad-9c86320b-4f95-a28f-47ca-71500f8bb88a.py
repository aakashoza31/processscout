import sand3d as s3d

OUTER_RADIUS = 45.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
CHAMFER_DIM = 0.5
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 5.0

INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS

body = s3d.extrude("housing", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
halfspace = s3d.at(s3d.box("halfspace", OUTER_RADIUS + WALL_THICKNESS, 2 * (OUTER_RADIUS + WALL_THICKNESS), HEIGHT + 2 * WALL_THICKNESS), x=-(OUTER_RADIUS + WALL_THICKNESS) / 2)
body = s3d.intersect(body, halfspace)
cavity = s3d.at(s3d.cylinder("interior cutter", 2 * INNER_RADIUS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), z=0)
body = s3d.cut(body, pocket)
