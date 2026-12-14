import sand3d as s3d

SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 80.0
BEARING_SEAT_DIAMETER = 20.0
BEARING_SEAT_DEPTH = 8.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 12.0
SPLIT_GROOVE_THICKNESS = 6.0
CHAMFER_SIZE = 1.0

shaft = s3d.cylinder("SplitWaterPumpShaft", SHAFT_DIAMETER, SHAFT_LENGTH)
s3d.hole(shaft, BEARING_SEAT_DIAMETER, depth=BEARING_SEAT_DEPTH, on=shaft.face("top"))
s3d.pocket(shaft, s3d.rect(KEYWAY_WIDTH, SHAFT_LENGTH), depth=KEYWAY_DEPTH + SHAFT_DIAMETER / 2, on=shaft.face("top"))
groove_profile = s3d.poly([
    s3d.spline([(-SHAFT_LENGTH / 2, 0), (-SHAFT_LENGTH / 4, 2), (0, 5), (SHAFT_LENGTH / 4, 2), (SHAFT_LENGTH / 2, 0)]),
    (SHAFT_LENGTH / 2, SPLIT_GROOVE_THICKNESS),
    (-SHAFT_LENGTH / 2, SPLIT_GROOVE_THICKNESS),
])
groove = s3d.at(s3d.extrude("split groove cutter", groove_profile, SPLIT_GROOVE_THICKNESS), rx=90)
s3d.cut(shaft, groove)
s3d.chamfer(shaft, CHAMFER_SIZE, angle=45)
