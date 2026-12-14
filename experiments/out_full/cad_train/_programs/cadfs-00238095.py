import sand3d as s3d

HALF_LENGTH = 27.5
HALF_WIDTH = 1.5
ARC_START_X = -25.56
ARC_LEFT_X = -27.5
ARC_MID_X = -26.79
ARC_MID_Y = 1.08
THICKNESS = 0.5

profile = s3d.poly([
    (HALF_LENGTH, HALF_WIDTH),
    (ARC_START_X, HALF_WIDTH),
    s3d.tangent_arc((ARC_LEFT_X, 0.0)),
    s3d.tangent_arc((ARC_START_X, -HALF_WIDTH)),
    (HALF_LENGTH, -HALF_WIDTH),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)