import sand3d as s3d
DEPTH = 355.6
BASE_WIDTH = 101.6
NOTCH_WIDTH = 25.4
PROFILE_HEIGHT = 355.6
SHOULDER_HEIGHT = 266.65
NOTCH_LOW_HEIGHT = 250.1
NOTCH_HIGH_HEIGHT = 272.84
SLOPE_START_HEIGHT = 266.65
profile = s3d.poly([(38.1, 0), (38.1, SHOULDER_HEIGHT), (63.5, NOTCH_LOW_HEIGHT), (63.5, NOTCH_HIGH_HEIGHT), (-63.5, PROFILE_HEIGHT), (-63.5, 0)])
part = s3d.extrude("ProfileExtrusion", profile, DEPTH, on=s3d.Frame((0, -177.8, 0), normal=(0, 1, 0), up=(0, 0, 1)))