import sand3d as s3d

INNER_RADIUS = 0.25
OUTER_RADIUS = 0.252
EXTRUSION_DEPTH = 2.0
EXTRUSION_OFFSET = 25.0

outer_a = s3d.cylinder("outer_a", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
outer_b = s3d.at(s3d.cylinder("outer_b", OUTER_RADIUS * 2, EXTRUSION_DEPTH), x=0.5, y=0.0448)
s3d.join(outer_a, outer_b)
s3d.hole(outer_a, INNER_RADIUS * 2, on=(0, 0))
s3d.hole(outer_a, INNER_RADIUS * 2, on=(0.5, 0.0448))
s3d.transform(outer_a, x=-0.502, y=-0.2744)