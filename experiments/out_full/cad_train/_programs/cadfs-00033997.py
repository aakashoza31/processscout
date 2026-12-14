import sand3d as s3d

DIAMETER = 20.95
HEIGHT = 74
LOWER_HEIGHT = 48
TOP_DIAMETER = 16
TAPER_HEIGHT = HEIGHT - LOWER_HEIGHT
RECESS_SIZE = 9
RECESS_DEPTH = 3

body = s3d.cylinder("body", DIAMETER, LOWER_HEIGHT)
upper = s3d.at(s3d.cone("upper", DIAMETER, TAPER_HEIGHT, d2=TOP_DIAMETER), z=LOWER_HEIGHT)
s3d.join(body, upper)

recess = s3d.extrude("recess", s3d.polygon(3, RECESS_SIZE), RECESS_DEPTH)
recess = s3d.at(recess, x=-3, y=0, z=HEIGHT-RECESS_DEPTH)
s3d.cut(body, recess)