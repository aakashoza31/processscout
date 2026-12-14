import sand3d as s3d

HALF_WIDTH = 300
HALF_DEPTH = 300
HEIGHT = 1900

body = s3d.extrude("ExtrudedSolid", s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), HEIGHT)