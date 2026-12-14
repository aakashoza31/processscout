import sand3d as s3d
LENGTH = 58.23
HEIGHT = 26.3
SLOPE_START_X = 25.1
SLOPE_END_Y = 15.07
HALF_DEPTH = 25
profile = [(-LENGTH, 0), (0, 0), (0, HEIGHT), (-SLOPE_START_X, HEIGHT), (-LENGTH, SLOPE_END_Y)]
part = s3d.extrude("ExtrudedProfile", profile, 2 * HALF_DEPTH, both=True)
s3d.at(part, x=LENGTH / 2)