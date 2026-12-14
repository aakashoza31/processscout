import sand3d as s3d

HALF_WIDTH = 50.03
HALF_LENGTH = 54.14
DEPTH = 25.4

profile = s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH)
solid = s3d.extrude("ExtrudedProfile", profile, DEPTH)