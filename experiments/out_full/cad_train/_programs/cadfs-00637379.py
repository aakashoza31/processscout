import sand3d as s3d

WIDTH = 46.79
HEIGHT = 36.62
EXTRUDE_DEPTH = 60.452
EXTRUDE_OFFSET = 25.4

body = s3d.box("body", WIDTH, HEIGHT, EXTRUDE_DEPTH)
cap = s3d.at(s3d.cylinder("end cap", 2 * WIDTH, HEIGHT), x=WIDTH / 2, y=HEIGHT / 2, z=EXTRUDE_DEPTH, rx=90)
body = s3d.join(body, cap)