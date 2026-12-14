import sand3d as s3d

OUTER_HALF_WIDTH = 91.9
OUTER_HALF_HEIGHT = 58.37
EXTRUSION_DEPTH = 121.92
WALL = 2.54
NOTCH_HALF_WIDTH = 38.78
NOTCH_FLOOR = 18.36
NOTCH_RIGHT = 38.61
HOLE_DIAMETER = 25.4

outer = s3d.extrude("OuterShell", s3d.poly([(-OUTER_HALF_WIDTH, -OUTER_HALF_HEIGHT), (OUTER_HALF_WIDTH, -OUTER_HALF_HEIGHT), (OUTER_HALF_WIDTH, OUTER_HALF_HEIGHT), (NOTCH_RIGHT, OUTER_HALF_HEIGHT), (NOTCH_RIGHT, NOTCH_FLOOR), (-NOTCH_HALF_WIDTH, NOTCH_FLOOR), (-NOTCH_HALF_WIDTH, OUTER_HALF_HEIGHT), (-OUTER_HALF_WIDTH, OUTER_HALF_HEIGHT)]), EXTRUSION_DEPTH, both=True)
inner_half_width = OUTER_HALF_WIDTH - WALL
inner_bottom = -OUTER_HALF_HEIGHT + WALL
inner_top = OUTER_HALF_HEIGHT + WALL
inner_depth_half = EXTRUSION_DEPTH / 2 - WALL
interior = s3d.extrude("Interior", s3d.rect(2 * inner_half_width, inner_top - inner_bottom), 2 * inner_depth_half, both=True, on=s3d.Frame((0, (inner_top + inner_bottom) / 2, 0)))
s3d.cut(outer, interior)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))