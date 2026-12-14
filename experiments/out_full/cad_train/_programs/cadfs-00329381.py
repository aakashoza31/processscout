import sand3d as s3d

OUTER_WIDTH = 44.45
OUTER_HEIGHT = 44.45
WALL_OFFSET = 3.175
EXTRUSION_DEPTH = 355.6
END_CUT_DEPTH = 25.4

slope = END_CUT_DEPTH / OUTER_WIDTH
section = s3d.poly([(-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2 + WALL_OFFSET), (-OUTER_WIDTH / 2 + WALL_OFFSET, -OUTER_HEIGHT / 2 + WALL_OFFSET), (-OUTER_WIDTH / 2 + WALL_OFFSET, OUTER_HEIGHT / 2), (-OUTER_WIDTH / 2, OUTER_HEIGHT / 2)])
start = s3d.Frame((0, 0, END_CUT_DEPTH / 2), normal=(-slope, 0, 1), up=(0, 1, 0))
finish = s3d.Frame((0, 0, EXTRUSION_DEPTH - END_CUT_DEPTH / 2), normal=(slope, 0, 1), up=(0, 1, 0))
solid = s3d.loft("parametric_solid", s3d.at(section, on=start), s3d.at(section, on=finish))