import sand3d as s3d
LEFT_X = -10.0
SHOULDER_X = 0.0
TIP_X = 14.42
BODY_RADIUS = 0.875
TIP_RADIUS = 0.025

LENGTH = TIP_X - LEFT_X
SHOULDER_LENGTH = SHOULDER_X - LEFT_X
solid = s3d.revolve("RevolvedSolid", [(0, 0), (BODY_RADIUS, 0), (BODY_RADIUS, SHOULDER_LENGTH), (TIP_RADIUS, LENGTH), (0, LENGTH)])
solid = s3d.transform(solid, ry=90, x=-LENGTH / 2, z=BODY_RADIUS)
