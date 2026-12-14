import sand3d as s3d
LENGTH = 80.0
OUTER_WIDTH_A = 30.0
OUTER_HEIGHT_A = 40.0
WALL_THICKNESS_A = 5.0
OPENING_WIDTH_A = 12.0
OUTER_WIDTH_B = 40.0
OUTER_HEIGHT_B = 30.0
WALL_THICKNESS_B = 6.0
OPENING_WIDTH_B = 10.0
PLATE_THICKNESS = 1.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
cut_width_a = OUTER_WIDTH_A - OPENING_WIDTH_A - WALL_THICKNESS_A
cut_height_a = OUTER_HEIGHT_A - 2 * WALL_THICKNESS_A
cut_center_x_a = -OUTER_WIDTH_A / 2 + WALL_THICKNESS_A + cut_width_a / 2
cut_width_b = OUTER_WIDTH_B - OPENING_WIDTH_B - WALL_THICKNESS_B
cut_height_b = OUTER_HEIGHT_B - 2 * WALL_THICKNESS_B
cut_center_x_b = -OUTER_WIDTH_B / 2 + WALL_THICKNESS_B + cut_width_b / 2
outer_a = s3d.rect(OUTER_WIDTH_A, OUTER_HEIGHT_A)
outer_b = s3d.at(s3d.rect(OUTER_WIDTH_B, OUTER_HEIGHT_B), z=LENGTH)
inner_a = s3d.at(s3d.rect(cut_width_a, cut_height_a), x=cut_center_x_a)
inner_b = s3d.at(s3d.rect(cut_width_b, cut_height_b), x=cut_center_x_b, z=LENGTH)
body = s3d.loft("LoftedFrame", outer_a, outer_b)
void = s3d.loft("Interior", inner_a, inner_b)
s3d.cut(body, void)
s3d.chamfer(body, CHAMFER_DIST)
hole_y_offset = OUTER_HEIGHT_A / 2 - WALL_THICKNESS_A - HOLE_DIAMETER / 2
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING).move(x=OUTER_WIDTH_B / 2, z=LENGTH / 2).turn(ry=90))
pocket_depth = WALL_THICKNESS_A - 1.0
pocket_tool = s3d.at(s3d.box("LighteningPocketTool", pocket_depth, POCKET_WIDTH, POCKET_HEIGHT), x=-OUTER_WIDTH_A / 2 + pocket_depth / 2, z=LENGTH / 2)
s3d.cut(body, pocket_tool)