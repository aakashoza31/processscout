import sand3d as s3d

RADIUS = 14.1351
HEIGHT = 11.303
EDGE_FILLET = 0.254
HOLE_RADIUS = 0.381
HOLE_DEPTH = 25.4
SEGMENTS = 128

body = s3d.cylinder("Body", RADIUS * 2, HEIGHT)
s3d.soften(body, EDGE_FILLET, angle=30)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(0, 0))