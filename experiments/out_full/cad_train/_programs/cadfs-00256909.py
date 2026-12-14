import sand3d as s3d

BODY_RADIUS = 17.5
BODY_LENGTH = 100.0
GROOVE_DEPTH = 1.0
GROOVE_WIDTH = 1.6
END_OFFSET = 5.0

inner_radius = BODY_RADIUS - GROOVE_DEPTH
first_groove_end = END_OFFSET + GROOVE_WIDTH
second_groove_start = BODY_LENGTH - END_OFFSET - GROOVE_WIDTH
second_groove_end = BODY_LENGTH - END_OFFSET

body = s3d.revolve("GroovedCylinder", [(0, 0), (BODY_RADIUS, 0), (BODY_RADIUS, END_OFFSET), (inner_radius, END_OFFSET), (inner_radius, first_groove_end), (BODY_RADIUS, first_groove_end), (BODY_RADIUS, second_groove_start), (inner_radius, second_groove_start), (inner_radius, second_groove_end), (BODY_RADIUS, second_groove_end), (BODY_RADIUS, BODY_LENGTH), (0, BODY_LENGTH)])
s3d.transform(body, x=-BODY_LENGTH / 2, z=BODY_RADIUS, ry=90)