import sand3d as s3d

WIDTH = 177.8
HEIGHT = 101.6
CORNER_RADIUS = 12.7
DEPTH = 127.0

body = s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.at(body, rx=180, z=DEPTH)