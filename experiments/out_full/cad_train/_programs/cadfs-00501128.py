import sand3d as s3d
PATH_RADIUS = 44.73
PROFILE_WIDTH = 8.0
PROFILE_HEIGHT = 33.0
CORNER_RADIUS = 2.0
path = s3d.arc(r=PATH_RADIUS)
profile = s3d.rect(PROFILE_WIDTH, PROFILE_HEIGHT, r=CORNER_RADIUS)
ring = s3d.sweep("SweptRoundedRing", profile, path, frenet=True)
s3d.at(ring, z=PROFILE_HEIGHT / 2)