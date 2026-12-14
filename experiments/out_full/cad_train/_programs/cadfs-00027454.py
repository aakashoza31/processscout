import sand3d as s3d

LEFT_ARC_CENTER_X = -40.5
RIGHT_X = 54.0
HALF_WIDTH = 13.5
DEPTH = 33.75

profile = s3d.poly([
    s3d.arc(center=(LEFT_ARC_CENTER_X, 0), r=HALF_WIDTH, start=90, end=270),
    (RIGHT_X, -HALF_WIDTH),
    (RIGHT_X, HALF_WIDTH),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
s3d.at(part, z=DEPTH / 2)