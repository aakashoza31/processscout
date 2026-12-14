import sand3d as s3d

HALF_DIAGONAL_X = 17.2
HALF_DIAGONAL_Y = 37.75
CONSTRUCTION_CIRCLE_RADIUS = 41.48
LOFT_HEIGHT = 100.0
APEX_X = -21.53
APEX_Y = 26.36

base_profile = s3d.poly([(-HALF_DIAGONAL_X, -HALF_DIAGONAL_Y), (-HALF_DIAGONAL_Y, HALF_DIAGONAL_X), (HALF_DIAGONAL_X, HALF_DIAGONAL_Y), (HALF_DIAGONAL_Y, -HALF_DIAGONAL_X)])
tip_profile = s3d.at(s3d.circle(0.001), x=APEX_X, y=APEX_Y, z=LOFT_HEIGHT)
solid = s3d.loft("LoftedSolid", base_profile, tip_profile)