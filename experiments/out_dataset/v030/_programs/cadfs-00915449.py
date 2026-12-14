import sand3d as s3d

HALF_LENGTH = 241.3
SHORT_LEFT_X = -152.4
HALF_HEIGHT = 44.45
EXTRUSION_DEPTH = 12.7
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([(HALF_LENGTH, HALF_HEIGHT), (-HALF_LENGTH, HALF_HEIGHT), (SHORT_LEFT_X, -HALF_HEIGHT), (HALF_LENGTH, -HALF_HEIGHT)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
part = s3d.at(part, z=0)
