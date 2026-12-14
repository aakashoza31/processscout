import sand3d as s3d
OUTER_RADIUS = 25.4
INNER_HEX_RADIUS = 12.7
HOLE_RADIUS = 9.525
BASE_THICKNESS = 6.35
RAISED_HEIGHT = 3.175
SIDE_COUNT = 6
outer = s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS)
inner = s3d.polygon(SIDE_COUNT, 2 * INNER_HEX_RADIUS)
low_outer = s3d.at(outer, z=BASE_THICKNESS, rz=90)
high_inner = s3d.at(inner, z=BASE_THICKNESS + RAISED_HEIGHT, rz=90)
upper = s3d.loft("sloped hex", low_outer, high_inner)
base_profile = s3d.at(s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS), rz=90)
base = s3d.extrude("base", base_profile, BASE_THICKNESS)
s3d.join(base, upper)
s3d.hole(base, 2 * HOLE_RADIUS)
