import sand3d as s3d

PROFILE_HEIGHT = 25
PROFILE_BOTTOM_X = -75
PROFILE_TOP_X = -68.3
EXTRUSION_DEPTH = 12

profile = s3d.poly([(0, 0), (0, PROFILE_HEIGHT), (PROFILE_TOP_X, PROFILE_HEIGHT), (PROFILE_BOTTOM_X, 0)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=37.5)