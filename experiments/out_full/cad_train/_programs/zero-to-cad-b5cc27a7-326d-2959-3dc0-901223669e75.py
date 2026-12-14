import sand3d as s3d

OUTER_RADIUS = 80
NECK_RADIUS = 5
PROFILE_BASE = 12
PROFILE_STEP = 3

profile = [(0, 33), (NECK_RADIUS, 33), (NECK_RADIUS, 18), (OUTER_RADIUS, 3), (OUTER_RADIUS, 0), (NECK_RADIUS, 15), (NECK_RADIUS, 30), (0, 30)]
body = s3d.revolve("RevolvedProfile", profile)