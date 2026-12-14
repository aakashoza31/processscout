import sand3d as s3d

INNER_RADIUS = 101.6
OUTER_RADIUS = 127
AXIAL_WIDTH = 25.4

solid = s3d.revolve("RevolvedSolid", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (INNER_RADIUS, AXIAL_WIDTH)])
solid = s3d.transform(solid, x=-AXIAL_WIDTH / 2, y=0, z=OUTER_RADIUS, ry=90)