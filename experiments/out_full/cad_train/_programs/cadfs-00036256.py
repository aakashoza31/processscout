import sand3d as s3d

LENGTH = 254.0
THICKNESS = 1.0668
STRAIGHT_WIDTH = 11.2
END_RADIUS = 14.2875 - STRAIGHT_WIDTH
HOLE_X = 5.08
HOLE_RADIUS = 1.5875
HOLE_PITCH = 25.4
HOLE_COUNT = 10
NOTCH_START = 10.95
NOTCH_END = 14.7
NOTCH_WIDTH = NOTCH_END - NOTCH_START
NOTCH_PITCH = 25.4
NOTCH_LENGTH = 12.7
NOTCH_COUNT = 10

profile = s3d.poly([(0, 0), (STRAIGHT_WIDTH, 0), s3d.arc(center=(STRAIGHT_WIDTH + END_RADIUS, THICKNESS / 2), r=END_RADIUS, start=-90, end=90), (0, THICKNESS)])
part = s3d.transform(s3d.extrude("ParametricPart", profile, LENGTH), y=LENGTH / 2, rx=90)
notch_tool = s3d.box("notch", NOTCH_WIDTH, NOTCH_LENGTH, THICKNESS * 4)
s3d.cut(part, s3d.at(notch_tool, on=s3d.grid(NOTCH_COUNT, 1, NOTCH_PITCH).move(x=(NOTCH_START + NOTCH_END) / 2, y=-LENGTH / 2 + NOTCH_LENGTH / 2, z=THICKNESS / 2)))
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COUNT, 1, HOLE_PITCH).move(x=HOLE_X, y=-LENGTH / 2 + HOLE_PITCH / 2, z=THICKNESS / 2))