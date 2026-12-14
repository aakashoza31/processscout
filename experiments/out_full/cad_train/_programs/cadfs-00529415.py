import sand3d as s3d

OUTER_RADIUS = 25
INNER_RADIUS = 10
THICKNESS = 7.5
NOTCH_WIDTH = 6
NOTCH_INNER_RADIUS = 19
CIRCLE_SEGMENTS = 128

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(part, INNER_RADIUS * 2)
notch_depth = OUTER_RADIUS - NOTCH_INNER_RADIUS
notch_center = NOTCH_INNER_RADIUS + notch_depth / 2
cutter = s3d.box("notch cutter", NOTCH_WIDTH, notch_depth, THICKNESS * 2)
cutters = s3d.at(cutter, on=[s3d.Frame((0, notch_center, 0)), s3d.Frame((0, -notch_center, 0))], z=-THICKNESS / 2)
s3d.cut(part, cutters)
side_cutter = s3d.box("side notch cutter", notch_depth, NOTCH_WIDTH, THICKNESS * 2)
side_cutters = s3d.at(side_cutter, on=[s3d.Frame((notch_center, 0, 0)), s3d.Frame((-notch_center, 0, 0))], z=-THICKNESS / 2)
s3d.cut(part, side_cutters)