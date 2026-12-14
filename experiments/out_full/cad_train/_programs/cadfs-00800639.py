import sand3d as s3d

PROFILE_WIDTH = 50.8
PROFILE_HEIGHT = 101.6
CORNER_RADIUS = 6.35
EXTRUSION_DEPTH = 2946.4

profile = s3d.rect(PROFILE_WIDTH, PROFILE_HEIGHT, r=CORNER_RADIUS)
solid = s3d.extrude("RoundedExtrusion", profile, EXTRUSION_DEPTH)
