import sand3d as s3d

TOP_X = 46.8
TOP_Y = 64.41
SIDE_X = 75.72
SIDE_Y = -24.6
BOTTOM_Y = -79.61
BORE_RADIUS = 53.41
DEPTH = 163.83

body = s3d.extrude("Body", s3d.poly([(-TOP_X, TOP_Y), (TOP_X, TOP_Y), (SIDE_X, SIDE_Y), (0, BOTTOM_Y), (-SIDE_X, SIDE_Y)]), DEPTH)
s3d.hole(body, 2 * BORE_RADIUS)