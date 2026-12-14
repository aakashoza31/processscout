import sand3d as s3d
import math

ARC_RADIUS = 63.5
EXTRUSION_DEPTH = 50.0
ARC_START_X = -31.44
ARC_START_Y = -55.17
ARC_END_X = 31.44
ARC_END_Y = -55.17
PROFILE_TOP_Y = 0.0

profile = s3d.poly([
    s3d.arc(center=(0, 31.75), r=ARC_RADIUS,
            start=math.degrees(math.atan2(ARC_START_Y, ARC_START_X)),
            end=math.degrees(math.atan2(ARC_END_Y, ARC_END_X))),
    (ARC_END_X, ARC_END_Y + 31.75),
    (ARC_END_X, PROFILE_TOP_Y + 31.75),
    (ARC_START_X, PROFILE_TOP_Y + 31.75),
])
shape = s3d.extrude("ExtrudedArcProfile", profile, EXTRUSION_DEPTH)