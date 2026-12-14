import sand3d as s3d

MAJOR_RADIUS = 220.25
OUTER_SECTION_RADIUS = 7.75
INNER_SECTION_RADIUS = 6.75

outer = s3d.torus("Torus", MAJOR_RADIUS * 2, OUTER_SECTION_RADIUS * 2)
inner = s3d.torus("Inner", MAJOR_RADIUS * 2, INNER_SECTION_RADIUS * 2)
s3d.cut(outer, inner)