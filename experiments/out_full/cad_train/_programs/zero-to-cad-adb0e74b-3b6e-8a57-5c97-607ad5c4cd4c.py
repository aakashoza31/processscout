import sand3d as s3d

WIDTH = 76.15
THICKNESS = 20
HEIGHT = 100.3
OUTER_RADIUS = HEIGHT / 2
INNER_RADIUS = OUTER_RADIUS - 11
OPENING_EDGE = -26

outer = s3d.cylinder("outer", OUTER_RADIUS * 2, THICKNESS)
inner = s3d.at(s3d.cylinder("inner", INNER_RADIUS * 2, THICKNESS + 2), z=-1)
outer = s3d.cut(outer, inner)
outer = s3d.at(outer, rx=90, z=OUTER_RADIUS)
opening = s3d.at(s3d.box("opening", 60, THICKNESS + 2, HEIGHT + 2), x=OPENING_EDGE - 30, y=-THICKNESS/2, z=-1)
outer = s3d.cut(outer, opening)
outer = s3d.transform(outer, mirror="x")