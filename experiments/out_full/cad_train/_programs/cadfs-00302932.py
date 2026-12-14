import sand3d as s3d

LENGTH = 342.9
WIDTH = 88.9
DEPTH = 38.1
FILLET_RADIUS = 5.08

solid = s3d.extrude("FilletedRectangularSolid", s3d.rect(DEPTH, WIDTH, r=FILLET_RADIUS), LENGTH, both=True)
s3d.at(solid, ry=90, z=DEPTH / 2)