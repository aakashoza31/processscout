import sand3d as s3d

WIDTH = 139.7
HEIGHT = 228.6
DEPTH = 38.1
FILLET_RADIUS = 2.54

solid = s3d.extrude("RoundedRectangularSolid", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), DEPTH, both=True)
s3d.at(solid, z=DEPTH / 2)