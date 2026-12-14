import sand3d as s3d

WIDTH = 38.1
HEIGHT = 19.05
CORNER_RADIUS = 3.175
DEPTH = 1219.2

profile = s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS)
part = s3d.extrude("RoundedExtrusion", profile, DEPTH)
s3d.at(part, x=0, y=0)
