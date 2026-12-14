import sand3d as s3d
OUTER_WIDTH = 172.0
OUTER_HEIGHT = 108.0
OUTER_DEPTH = 62.0
WALL = 5.0
HOLE_RADIUS = 5.0
body = s3d.box("Body", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity = s3d.box("Cavity", OUTER_WIDTH - 2.0 * WALL, OUTER_HEIGHT - 2.0 * WALL, OUTER_DEPTH - WALL)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_RADIUS * 2.0, depth=WALL * 3.0, on=body.face("top"))