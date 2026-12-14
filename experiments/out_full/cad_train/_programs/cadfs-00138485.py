import sand3d as s3d
import math
BODY_RADIUS = 12.7
LUG_CENTER_RADIUS = 18.26
LUG_RADIUS = 2.15
OUTER_CARDINAL_RADIUS = 22.225
OUTER_DIAGONAL_RADIUS = math.sqrt(17.01**2 + 3.97**2)
PART_DEPTH = 10.795
COUNTERBORE_RADIUS = 14.2875
COUNTERBORE_DEPTH = 7.9375
TAB_WIDTH = 7.9375

part = s3d.extrude("body", s3d.circle(OUTER_DIAGONAL_RADIUS * 2), PART_DEPTH)
tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_WIDTH), PART_DEPTH), on=s3d.ring(4, LUG_CENTER_RADIUS))
s3d.join(part, tabs)
s3d.hole(part, BODY_RADIUS * 2, on=(0, 0, PART_DEPTH + 1))
s3d.hole(part, LUG_RADIUS * 2, on=s3d.ring(4, LUG_CENTER_RADIUS).move(z=PART_DEPTH + 1))
s3d.hole(part, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=(0, 0, PART_DEPTH))