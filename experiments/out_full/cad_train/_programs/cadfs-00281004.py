import sand3d as s3d

OUTER_HALF_WIDTH = 42.5
OUTER_HALF_HEIGHT = 52.0
INNER_HALF_WIDTH = 25.5
INNER_HALF_HEIGHT = 35.0
THICKNESS = 15.0
DIAGONAL_TOP_Y = 21.72
DIAGONAL_BOTTOM_Y = -DIAGONAL_TOP_Y
INNER_ENDPOINT_X = 20.86

part = s3d.extrude("plate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT), THICKNESS)
opening_tool = s3d.at(s3d.extrude("opening_tool", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_HEIGHT), THICKNESS + 2), z=-1)
s3d.cut(part, opening_tool)
negative_bar = s3d.extrude("negative_diagonal", s3d.poly([(-INNER_HALF_WIDTH, DIAGONAL_TOP_Y), (INNER_ENDPOINT_X, -INNER_HALF_HEIGHT), (INNER_HALF_WIDTH, -DIAGONAL_BOTTOM_Y), (-INNER_ENDPOINT_X, INNER_HALF_HEIGHT)]), THICKNESS)
s3d.join(part, negative_bar)
positive_bar = s3d.extrude("positive_diagonal", s3d.poly([(-INNER_HALF_WIDTH, DIAGONAL_BOTTOM_Y), (INNER_ENDPOINT_X, INNER_HALF_HEIGHT), (INNER_HALF_WIDTH, DIAGONAL_TOP_Y), (-INNER_ENDPOINT_X, -INNER_HALF_HEIGHT)]), THICKNESS)
s3d.join(part, positive_bar)