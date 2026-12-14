import sand3d as s3d

HUB_RADIUS = 15.0
HUB_HEIGHT = 12.0
MID_RADIUS = 18.0
MID_SECTION_HEIGHT = 10.0
COVER_RADIUS = 30.0
COVER_THICKNESS = 8.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_RADIUS = 20.0
HOLE_COUNT = 12
CHAMFER_SIZE = 0.5

LOFT_HEIGHT = HUB_HEIGHT + MID_SECTION_HEIGHT
body = s3d.loft("Lofted solid",
    s3d.at(s3d.circle(HUB_RADIUS * 2), z=0),
    s3d.at(s3d.circle(MID_RADIUS * 2), z=HUB_HEIGHT),
    s3d.at(s3d.polygon(8, COVER_RADIUS), z=LOFT_HEIGHT, rz=22.5))
s3d.chamfer(body, CHAMFER_SIZE, angle=1.0)
s3d.transform(body, x=-0.0202)
