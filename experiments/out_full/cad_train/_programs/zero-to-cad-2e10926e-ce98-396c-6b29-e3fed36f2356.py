import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_HEIGHT = 2
HOLE_DIAMETER = 2
CYLINDER_RADIUS = 3
CYLINDER_HEIGHT = 2

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.hole(base, HOLE_DIAMETER)
cylinder = s3d.at(s3d.cylinder("Cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), z=BASE_HEIGHT / 2)
s3d.join(base, cylinder)