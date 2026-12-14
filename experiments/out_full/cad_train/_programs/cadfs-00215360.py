import sand3d as s3d

HALF_LENGTH = 52.0
BASE_WIDTH = 49.0
BASE_THICKNESS = 1.5
RAIL_HEIGHT = 15.0
CHAMFER_WIDTH = 2.0
UPPER_RAIL_INNER = 7.57
UPPER_RAIL_OUTER = 14.53
LOWER_RAIL_INNER = -7.57
LOWER_RAIL_OUTER = -14.53
LEFT_RAIL_END = -36.71
LEFT_RAIL_START = -52.43
UPPER_LEFT_INNER = 1.95
UPPER_LEFT_OUTER = 14.53
LOWER_LEFT_INNER = -17.81
LOWER_LEFT_OUTER = -2.54

base = s3d.box("Base", 2 * HALF_LENGTH, BASE_WIDTH, BASE_THICKNESS)
upper_rail = s3d.box("UpperRail", 2 * HALF_LENGTH, UPPER_RAIL_OUTER - UPPER_RAIL_INNER, RAIL_HEIGHT)
upper_rail = s3d.at(upper_rail, y=(UPPER_RAIL_OUTER + UPPER_RAIL_INNER) / 2, z=BASE_THICKNESS)
s3d.chamfer(upper_rail, CHAMFER_WIDTH, angle=30)
lower_rail = s3d.box("LowerRail", 2 * HALF_LENGTH, LOWER_RAIL_INNER - LOWER_RAIL_OUTER, RAIL_HEIGHT)
lower_rail = s3d.at(lower_rail, y=(LOWER_RAIL_OUTER + LOWER_RAIL_INNER) / 2, z=BASE_THICKNESS)
s3d.chamfer(lower_rail, CHAMFER_WIDTH, angle=30)
left_length = LEFT_RAIL_END - LEFT_RAIL_START
upper_left = s3d.box("UpperLeftExtension", left_length, UPPER_LEFT_OUTER - UPPER_LEFT_INNER, RAIL_HEIGHT)
upper_left = s3d.at(upper_left, x=(LEFT_RAIL_START + LEFT_RAIL_END) / 2, y=(UPPER_LEFT_OUTER + UPPER_LEFT_INNER) / 2, z=BASE_THICKNESS)
s3d.chamfer(upper_left, CHAMFER_WIDTH, angle=30)
lower_left = s3d.box("LowerLeftExtension", left_length, LOWER_LEFT_INNER - LOWER_LEFT_OUTER, RAIL_HEIGHT)
lower_left = s3d.at(lower_left, x=(LEFT_RAIL_START + LEFT_RAIL_END) / 2, y=(LOWER_LEFT_OUTER + LOWER_LEFT_INNER) / 2, z=BASE_THICKNESS)
s3d.chamfer(lower_left, CHAMFER_WIDTH, angle=30)
s3d.join(base, upper_rail, lower_rail, upper_left, lower_left)