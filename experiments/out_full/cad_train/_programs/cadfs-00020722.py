import sand3d as s3d

RADIUS = 88.9
HEIGHT = 12.7
SIDE_COUNT = 8

lower = s3d.polygon(SIDE_COUNT, 2 * RADIUS)
upper = s3d.at(s3d.polygon(SIDE_COUNT, 2 * RADIUS), rz=22.5, z=HEIGHT)
solid = s3d.loft("TwistedOctagonalLoft", lower, upper)