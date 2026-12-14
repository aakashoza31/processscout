import sand3d as s3d

OUTER_RADIUS = 46.0
BASE_INNER_RADIUS = 41.0
DOME_INNER_RADIUS = 9.0
BOSS_RADIUS = 9.0
BOSS_HEIGHT = 40.0

# MERIDIAN_PROFILE_POINTS: rounded radius-height control points defining the revolved shell and its smooth transitions.
profile = s3d.poly([
    (45.42, 0.0),
    s3d.arc(through=(45.68, 0.16), to=(45.66, 0.48)),
    s3d.arc(through=(31.41, 14.61), to=(13.42, 23.47)),
    s3d.arc(through=(12.39, 24.20), to=(12.0, 25.39)),
    (12.0, 37.0),
    s3d.arc(through=(11.12, 39.12), to=(9.0, 40.0)),
    (0.0, 40.0),
    (0.0, 37.0),
    (8.0, 37.0),
    s3d.arc(through=(8.71, 36.71), to=(9.0, 36.0)),
    (9.0, 23.05),
    s3d.arc(through=(9.39, 21.87), to=(10.40, 21.14)),
    s3d.arc(through=(26.89, 13.13), to=(40.41, 0.74)),
    s3d.arc(through=(41.10, 0.19), to=(41.96, 0.0)),
    (45.42, 0.0)
])
part = s3d.revolve("RevolvedPart", profile)