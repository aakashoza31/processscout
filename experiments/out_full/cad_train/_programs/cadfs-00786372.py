import sand3d as s3d

RADIUS = 40
FIRST_DEPTH = 30
SECOND_DEPTH = 40
OFFSET = 25

height = FIRST_DEPTH + SECOND_DEPTH
cylinder = s3d.cylinder("cylinder", 2 * RADIUS, height)
