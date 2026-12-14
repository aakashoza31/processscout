import sand3d as s3d

OUTER_X = 99.95
OUTER_Y = 96.9
INNER_X = 74.95
INNER_Y = 71.9
HEIGHT = 15
TRIM_DEPTH = OUTER_Y / 2

outer = s3d.extrude("outer", s3d.ellipse(OUTER_X, OUTER_Y), HEIGHT)
inner = s3d.extrude("inner", s3d.ellipse(INNER_X, INNER_Y), HEIGHT)
band = s3d.cut(outer, inner)
trim = s3d.at(s3d.box("trim", OUTER_X + 2, TRIM_DEPTH, HEIGHT + 2), y=TRIM_DEPTH / 2, z=-1)
band = s3d.cut(band, trim)
