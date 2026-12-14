import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
STAR_POINTS = 5
STAR_OUTER_RADIUS = 20.0
STAR_INNER_RADIUS = 10.0
HEX_HOLE_SIDE = 5.0
HEX_HOLE_DISTANCE = 30.0
CHAMFER_SIZE = 1.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
# Ten alternating outer and inner vertices of the five-point star, in angular order.
STAR_OUTLINE = [(20, 0), (8.09, 5.88), (6.18, 19.02), (-3.09, 9.51), (-16.18, 11.76), (-10, 0), (-16.18, -11.76), (-3.09, -9.51), (6.18, -19.02), (8.09, -5.88)]
star_tool = s3d.extrude("Star cutter", s3d.poly(STAR_OUTLINE), PLATE_THICKNESS * 2)
s3d.cut(plate, s3d.at(star_tool, z=-PLATE_THICKNESS / 2))
hex_tool = s3d.extrude("Hex cutter", s3d.polygon(6, HEX_HOLE_SIDE), PLATE_THICKNESS * 2)
hex_tools = s3d.at(hex_tool, z=-PLATE_THICKNESS / 2, on=s3d.ring(4, HEX_HOLE_DISTANCE))
s3d.cut(plate, hex_tools)
s3d.chamfer(plate, CHAMFER_SIZE)
