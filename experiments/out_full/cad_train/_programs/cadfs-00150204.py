import sand3d as s3d

OUTER_RADIUS = 22.225
INNER_RADIUS = 11.1125
THICKNESS = 3.175
LUG_CENTER_OFFSET = 11.79
LUG_RADIUS = 5.56
BOLT_HOLE_RADIUS = 2.15
SEGMENT_COUNT = 96

part = s3d.extrude("Flange", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(part, INNER_RADIUS * 2)
lugs = s3d.at(s3d.cylinder("Lug", LUG_RADIUS * 2, THICKNESS), on=s3d.grid(2, 2, LUG_CENTER_OFFSET * 2, LUG_CENTER_OFFSET * 2))
s3d.join(part, lugs)
s3d.hole(part, BOLT_HOLE_RADIUS * 2, on=s3d.grid(2, 2, LUG_CENTER_OFFSET * 2, LUG_CENTER_OFFSET * 2))