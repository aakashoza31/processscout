import sand3d as s3d
RADIUS = 1
ENDPOINT_X = 0.447
ENDPOINT_Y = -0.895
EXTRUSION_DEPTH = 1.5
EXTRUSION_OFFSET = 25
ARC_SEGMENTS = 96
PROFILE = s3d.poly([s3d.arc(center=(0, 0), r=RADIUS, start=-63.45, end=243.45), (ENDPOINT_X, ENDPOINT_Y)])
PART = s3d.extrude("D_profile_extrusion", PROFILE, EXTRUSION_DEPTH)
