import sand3d as s3d
import math

OUTER_RADIUS = 25.0
MIDDLE_RADIUS = 23.8
INNER_RADIUS = 22.5
OUTER_CHORD_X = 7.6
MIDDLE_CHORD_X = 8.8
INNER_CHORD_X = 10.1
START_OFFSET = 25.4
OUTER_DEPTH = 95.0
INNER_DEPTH = 93.7

outer_angle = math.degrees(math.acos(OUTER_CHORD_X / OUTER_RADIUS))
middle_angle = math.degrees(math.acos(MIDDLE_CHORD_X / MIDDLE_RADIUS))
inner_angle = math.degrees(math.acos(INNER_CHORD_X / INNER_RADIUS))
outer_y = math.sqrt(OUTER_RADIUS**2 - OUTER_CHORD_X**2)
middle_y = math.sqrt(MIDDLE_RADIUS**2 - MIDDLE_CHORD_X**2)
inner_y = math.sqrt(INNER_RADIUS**2 - INNER_CHORD_X**2)

outer_profile = s3d.poly([(OUTER_CHORD_X, -outer_y), s3d.arc(r=OUTER_RADIUS, start=-outer_angle, end=outer_angle), (OUTER_CHORD_X, outer_y)])
middle_profile = s3d.poly([(MIDDLE_CHORD_X, -middle_y), s3d.arc(r=MIDDLE_RADIUS, start=-middle_angle, end=middle_angle), (MIDDLE_CHORD_X, middle_y)])
inner_profile = s3d.poly([(INNER_CHORD_X, -inner_y), s3d.arc(r=INNER_RADIUS, start=-inner_angle, end=inner_angle), (INNER_CHORD_X, inner_y)])

body = s3d.extrude("Body", outer_profile, OUTER_DEPTH)
body = s3d.at(body, z=START_OFFSET)
middle_tool = s3d.extrude("Intermediate profile", middle_profile, INNER_DEPTH)
middle_tool = s3d.at(middle_tool, z=START_OFFSET)
inner_tool = s3d.extrude("Cavity", inner_profile, INNER_DEPTH)
inner_tool = s3d.at(inner_tool, z=START_OFFSET)
s3d.cut(body, inner_tool, middle_tool)
s3d.at(body, z=-START_OFFSET)
