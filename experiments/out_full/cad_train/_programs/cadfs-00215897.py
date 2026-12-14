import sand3d as s3d

LENGTH = 63.5
WIDTH = 15.875
THICKNESS = 6.35
HOLE_RADIUS = 3.5179
HOLE_SPACING_HALF = 22.733
EDGE_RADIUS = 1.524

body = s3d.box("Body", LENGTH, WIDTH, THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_SPACING_HALF, 0))
s3d.fillet(body, EDGE_RADIUS, edges="all")