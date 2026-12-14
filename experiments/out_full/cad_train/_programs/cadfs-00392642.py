import sand3d as s3d
OVERALL_LENGTH = 254.0
OVERALL_WIDTH = 25.4
BODY_THICKNESS = 12.7
HOLE_DIAMETER = 9.525
RELIEF_LENGTH = 19.05
RELIEF_HEIGHT = 6.35
RELIEF_WIDTH = 19.05
SIDE_OPENING_START = 50.8
SIDE_OPENING_LENGTH = 12.7
END_RADIUS = OVERALL_WIDTH / 2
body = s3d.extrude("ParametricPart", s3d.poly([(-127.0, -12.7), (127.0, -12.7), (127.0, 12.7), (-127.0, 12.7), s3d.arc(center=(-114.3, 0), r=END_RADIUS, start=90, end=270)]), BODY_THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=(-114.3, 0))
relief = s3d.box("Central relief", RELIEF_LENGTH, RELIEF_WIDTH, RELIEF_HEIGHT)
s3d.cut(body, s3d.at(relief, z=(BODY_THICKNESS - RELIEF_HEIGHT) / 2))
opening = s3d.box("Side opening", SIDE_OPENING_LENGTH, BODY_THICKNESS + OVERALL_WIDTH / 2, BODY_THICKNESS)
s3d.cut(body, s3d.at(opening, x=57.15, y=OVERALL_WIDTH / 4, z=0))