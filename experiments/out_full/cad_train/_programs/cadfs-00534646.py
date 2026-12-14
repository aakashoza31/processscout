import sand3d as s3d

LUG_SPACING = 200.0
OUTER_RADIUS = 10.0
BORE_RADIUS = 5.0
LUG_DEPTH = 20.0
STRAP_HALF_WIDTH = 7.0
STRAP_END_Y = 192.86
STRAP_LENGTH = 2.0 * STRAP_END_Y
STRAP_DEPTH = 12.0

strap = s3d.at(s3d.box("strap", 2.0 * STRAP_HALF_WIDTH, STRAP_LENGTH, STRAP_DEPTH), z=4.0)
lugs = s3d.at(s3d.tube("lugs", 2.0 * OUTER_RADIUS, 2.0 * BORE_RADIUS, LUG_DEPTH), on=[s3d.Frame((0, LUG_SPACING, 0)), s3d.Frame((0, -LUG_SPACING, 0))])
part = s3d.join(strap, lugs)
