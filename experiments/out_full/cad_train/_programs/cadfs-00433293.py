import sand3d as s3d
OUTER_RADIUS = 55.07
INNER_RADIUS = 49.34
HEIGHT = 127.0
CAVITY_DEPTH = 101.6
CAVITY_FLOOR_Z = HEIGHT - CAVITY_DEPTH
body = s3d.extrude("HollowCylinder", s3d.circle(OUTER_RADIUS * 2), HEIGHT)
s3d.hole(body, INNER_RADIUS * 2, depth=CAVITY_DEPTH, on=(0, 0, HEIGHT))