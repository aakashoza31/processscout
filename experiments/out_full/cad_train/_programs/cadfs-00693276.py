import sand3d as s3d

INNER_RADIUS = 173.21
OUTER_RADIUS = 193.99
TUBE_LENGTH = 300
START_OFFSET = 25
SIDE_COUNT = 6

outer = s3d.extrude("Hexagonal tube", s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS), TUBE_LENGTH)
outer = s3d.at(outer, rz=90)
inner = s3d.extrude("Inner opening", s3d.polygon(SIDE_COUNT, 2 * INNER_RADIUS), TUBE_LENGTH)
inner = s3d.at(inner, rz=90)
s3d.cut(outer, inner)