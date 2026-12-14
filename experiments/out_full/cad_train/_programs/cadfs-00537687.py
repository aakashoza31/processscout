import sand3d as s3d

WIDTH = 203.2
HEIGHT = 101.6
CORNER_RADIUS = 6.35
DEPTH = 1219.2

part = s3d.extrude("rounded_extrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.transform(part, z=0, rx=180)
