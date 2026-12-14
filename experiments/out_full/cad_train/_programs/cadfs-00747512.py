import sand3d as s3d

HANDLE_START = -20.0
HANDLE_END = 80.0
BLADE_TIP_X = 100.0
BODY_WIDTH = 13.0
THICKNESS = 5.0
HOLE_CENTER_Y = -6.5
TIP_RADIUS = 5.0
HOLE_DIAMETER_1 = 5.0
HOLE_DIAMETER_2 = 4.0
HOLE_DIAMETER_3 = 3.0
HOLE_DIAMETER_4 = 2.0

profile = s3d.poly([
    (HANDLE_START, 0), (51, 0),
    s3d.arc(center=(70, -2.5), r=2.5, start=180, end=0),
    s3d.arc(center=(64, -2), r=2, start=180, end=0),
    s3d.arc(center=(58, -1.5), r=1.5, start=180, end=0),
    s3d.arc(center=(52, -1), r=1, start=180, end=0),
    (HANDLE_END, 0), (BLADE_TIP_X, 0),
    s3d.arc(center=(BLADE_TIP_X, HOLE_CENTER_Y), r=TIP_RADIUS, start=90, end=-90),
    (BLADE_TIP_X, -BODY_WIDTH), (HANDLE_END, -BODY_WIDTH), (0, -BODY_WIDTH), (HANDLE_START, -BODY_WIDTH)
])
part = s3d.extrude("Knife", profile, THICKNESS)
s3d.at(part, z=25)
s3d.hole(part, HOLE_DIAMETER_1, on=[(70, HOLE_CENTER_Y)])
s3d.hole(part, HOLE_DIAMETER_2, on=[(64, HOLE_CENTER_Y)])
s3d.hole(part, HOLE_DIAMETER_3, on=[(58, HOLE_CENTER_Y)])
s3d.hole(part, HOLE_DIAMETER_4, on=[(52, HOLE_CENTER_Y)])
step = s3d.box("shoulder step tool", 10, BODY_WIDTH + 2, 1)
s3d.at(step, x=(34.27 + 44.27) / 2, y=HOLE_CENTER_Y, z=THICKNESS + 25 - 0.5)
s3d.cut(part, step)