import sand3d as s3d

LOWER_HEIGHT = 25.4
UPPER_HEIGHT = 12.7
LEFT_STEP = 6.35
RIGHT_STEP = 6.35
UPPER_WIDTH = 25.4
LOWER_LEFT = 0.0
LOWER_RIGHT = LOWER_LEFT + 12.7
PROFILE_LEFT = LOWER_LEFT - LEFT_STEP
PROFILE_RIGHT = LOWER_LEFT + UPPER_WIDTH - RIGHT_STEP
EXTRUSION_DEPTH = 31.75
FILLET_RADIUS = 5.08
TOP_HEIGHT = LOWER_HEIGHT + UPPER_HEIGHT

profile = s3d.poly([
    (-6.35, -19.05),
    (-6.35, 6.35),
    (-12.7, 6.35),
    (-12.7, 19.05),
    (12.7, 19.05),
    (12.7, 6.35),
    (6.35, 6.35),
    (6.35, -19.05),
])
solid = s3d.extrude("ParametricSolid", profile, EXTRUSION_DEPTH)
s3d.fillet(solid, FILLET_RADIUS, edges="top")