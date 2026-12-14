import sand3d as s3d

LENGTH = 310.0
OUTER_HALF = 15.0
OUTER_RADIUS = 5.0
INNER_HALF = 13.5
INNER_RADIUS = 3.5
CUT_LENGTH = 30.0
CUT_DEPTH = 25.0

outer = s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=OUTER_RADIUS)
inner = s3d.rect(2 * INNER_HALF, 2 * INNER_HALF, r=INNER_RADIUS)
profile = s3d.cut(s3d.extrude("outer profile", outer, LENGTH, both=True), s3d.extrude("inner void", inner, LENGTH + 2, both=True))
rail = s3d.transform(profile, ry=90, z=OUTER_HALF)

cutter_profile = s3d.poly([(-OUTER_HALF, -CUT_DEPTH / 2), (OUTER_HALF, -CUT_DEPTH / 2), (-OUTER_HALF, CUT_DEPTH / 2)])
cutter = s3d.extrude("triangular end cut", cutter_profile, CUT_LENGTH)
cutter = s3d.transform(cutter, x=-LENGTH / 2 + CUT_LENGTH / 2, ry=90)
s3d.cut(rail, cutter)