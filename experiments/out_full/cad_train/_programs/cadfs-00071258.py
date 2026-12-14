import sand3d as s3d

HALF_WIDTH = 35.83
HALF_DEPTH = 35.05
PROFILE_OFFSET = 10.0
LOFT_HEIGHT = 60.0

solid = s3d.loft("LoftedSolid",
    s3d.at(s3d.rect(2 * (HALF_WIDTH + PROFILE_OFFSET), 2 * (HALF_DEPTH + PROFILE_OFFSET)), z=0),
    s3d.at(s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), z=LOFT_HEIGHT),
    s3d.at(s3d.rect(2 * (HALF_WIDTH - PROFILE_OFFSET), 2 * (HALF_DEPTH - PROFILE_OFFSET)), z=2 * LOFT_HEIGHT))