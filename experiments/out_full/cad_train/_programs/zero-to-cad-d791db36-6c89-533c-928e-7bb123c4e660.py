import sand3d as s3d

LENGTH = 60
BASE_DIAMETER = 30
BASE_HEIGHT = 30
STRAP_WIDTH = 20
STRAP_THICKNESS = 5
HOLE_DIAMETER = 8

base = s3d.cylinder("base", BASE_DIAMETER, BASE_HEIGHT)
strap = s3d.at(s3d.extrude("strap", s3d.rect(LENGTH, STRAP_WIDTH), STRAP_THICKNESS), z=BASE_HEIGHT)
part = s3d.join(base, strap)
s3d.hole(part, HOLE_DIAMETER)