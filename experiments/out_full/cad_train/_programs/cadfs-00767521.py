import sand3d as s3d

OUTER_RADIUS = 20.5
INNER_RADIUS = 14.8
OUTER_DEPTH = 0.1
INNER_DEPTH = 0.4

outer = s3d.cylinder("Outer disk", OUTER_RADIUS * 2, OUTER_DEPTH)
inner = s3d.at(s3d.cylinder("Inner disk", INNER_RADIUS * 2, INNER_DEPTH), z=(OUTER_DEPTH - INNER_DEPTH) / 2)
s3d.join(outer, inner)
s3d.at(outer, z=INNER_DEPTH / 2)