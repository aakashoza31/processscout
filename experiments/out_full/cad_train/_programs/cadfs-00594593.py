import sand3d as s3d

LENGTH = 152.4
HEIGHT = 50.8
LOW_HEIGHT = 25.4
SHOULDER_X = 28.9
DEPTH = 76.2
END_OFFSET = 25.4
CUT_DEPTH = 25.4

base_profile = s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, LOW_HEIGHT), (SHOULDER_X, LOW_HEIGHT), (SHOULDER_X, HEIGHT), (0, HEIGHT)])
base = s3d.extrude("Base", base_profile, DEPTH)
ramp_profile = s3d.poly([(SHOULDER_X, LOW_HEIGHT), (LENGTH, LOW_HEIGHT), (SHOULDER_X, HEIGHT)])
ramp = s3d.extrude("Ramp", ramp_profile, DEPTH - 2 * CUT_DEPTH)
ramp = s3d.at(ramp, z=CUT_DEPTH)
s3d.join(base, ramp)