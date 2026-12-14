import sand3d as s3d

WIDTH = 76.19
HEIGHT = 76.57
DEPTH = 76.2
ARC_START_X = -55.95
ARC_START_Z = HEIGHT
ARC_MID_X = -42.4
ARC_MID_Z = 33.69
ARC_END_X = 0.0
ARC_END_Z = 18.71
profile = s3d.poly([
    (-WIDTH, 0), (0, 0), (ARC_END_X, ARC_END_Z),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Z), to=(ARC_START_X, ARC_START_Z)),
    (-WIDTH, HEIGHT),
])
block = s3d.extrude("ScoopedBlock", profile, DEPTH)
s3d.transform(block, x=WIDTH/2, y=DEPTH/2, rx=90)