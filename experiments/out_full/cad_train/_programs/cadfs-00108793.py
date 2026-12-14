import sand3d as s3d

INNER_RADIUS = 50
OUTER_RADIUS = 250
AXIAL_LENGTH = 9.84

annulus = s3d.at(s3d.tube("RevolvedAnnulus", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, AXIAL_LENGTH), rx=0, ry=90, x=AXIAL_LENGTH / 2, z=OUTER_RADIUS)
