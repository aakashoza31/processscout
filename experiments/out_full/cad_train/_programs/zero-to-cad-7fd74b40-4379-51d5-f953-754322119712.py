import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIM_HEIGHT = 8.0
RIM_OUTER_DIAMETER = 96.0
RIM_INNER_DIAMETER = 84.0
POLYGON_SIDES = 6

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
outer_rim = s3d.extrude("outer_rim", s3d.polygon(POLYGON_SIDES, RIM_OUTER_DIAMETER), RIM_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
inner_cutter = s3d.extrude("inner_cutter", s3d.polygon(POLYGON_SIDES, RIM_INNER_DIAMETER), RIM_HEIGHT + 2 * PLATE_THICKNESS, on=s3d.Frame((0, 0, 0)))
s3d.cut(outer_rim, inner_cutter)
s3d.join(base, outer_rim)