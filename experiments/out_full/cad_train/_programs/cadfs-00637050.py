import sand3d as s3d

BODY_WIDTH = 60
BODY_LENGTH = 85
BODY_DEPTH = 30
NOTCH_RADIUS = 4.1
NOTCH_HEIGHT = 10

body = s3d.box("Body", BODY_WIDTH, BODY_LENGTH, BODY_DEPTH)
profile = s3d.poly([
    (0, -NOTCH_RADIUS),
    (0, NOTCH_RADIUS),
    (-NOTCH_HEIGHT, NOTCH_RADIUS),
    s3d.arc(center=(-NOTCH_HEIGHT, 0), r=NOTCH_RADIUS, start=90, end=270),
    (-NOTCH_HEIGHT, -NOTCH_RADIUS),
])
tool = s3d.extrude("Arch cutter", profile, BODY_WIDTH + 2 * NOTCH_RADIUS)
tool = s3d.at(tool, x=-BODY_WIDTH / 2 - NOTCH_RADIUS, y=8 - BODY_LENGTH / 2, z=0, ry=90)
tool2 = s3d.at(s3d.copy(tool), y=76.6 - BODY_LENGTH / 2)
s3d.cut(body, tool, tool2)