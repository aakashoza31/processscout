import sand3d as s3d

OVERALL_HEIGHT = 66.675
BODY_RADIUS = 12.7
SHOULDER_HEIGHT = 57.15
CAP_RADIUS = 15.875
CAP_START_HEIGHT = 62.865
ARC_END_RADIUS = 12.065

profile = s3d.poly([
    (BODY_RADIUS, 0),
    (BODY_RADIUS, SHOULDER_HEIGHT),
    (CAP_RADIUS, SHOULDER_HEIGHT),
    (CAP_RADIUS, CAP_START_HEIGHT),
    s3d.arc(center=(ARC_END_RADIUS, CAP_START_HEIGHT), r=3.81, start=0, end=90),
    (0, OVERALL_HEIGHT),
    (0, 0),
])
part = s3d.revolve("RevolvedPart", profile)