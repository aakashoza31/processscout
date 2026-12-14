import sand3d as s3d

HALF_WIDTH = 314.325
HALF_HEIGHT = 152.4
THICKNESS = 19.05

profile = s3d.poly([
    s3d.spline([(0, HALF_HEIGHT), (-HALF_WIDTH, HALF_HEIGHT), (-HALF_WIDTH, HALF_HEIGHT), (-HALF_WIDTH, 0)], tangents=((-1, 0), (0, -1))),
    (HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, -HALF_HEIGHT),
    (-HALF_WIDTH, -HALF_HEIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS, both=True)
s3d.transform(part, rx=90)