import sand3d as s3d

RADIUS = 25.4
HEIGHT = 50.8
HALF_HEIGHT = HEIGHT / 2

body = s3d.cylinder("Body", RADIUS * 2, HEIGHT)
cutter = s3d.extrude("V cut", s3d.poly([(-RADIUS, 0), (RADIUS, 0), (0, HALF_HEIGHT)]), HEIGHT, both=True, on=s3d.Frame((0, 0, 0)).turn(rx=90))
s3d.cut(body, cutter)