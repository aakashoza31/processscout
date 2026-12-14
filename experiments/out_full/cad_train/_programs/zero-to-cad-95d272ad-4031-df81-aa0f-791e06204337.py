import sand3d as s3d

OVERALL_WIDTH = 80
OVERALL_HEIGHT = 60
THICKNESS = 4
CORNER_RADIUS = 6
HEX_RADIUS = 4
HEX_SPACING = 12
MARGIN = 8
SCREW_HOLE_DIAMETER = 3
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("Plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=CORNER_RADIUS), THICKNESS)
hex_tool = s3d.extrude("Hex cutter", s3d.polygon(6, HEX_RADIUS), THICKNESS * 2)
s3d.chamfer(hex_tool, CHAMFER_DISTANCE, edges="side")
hex_tool = s3d.at(hex_tool, z=-THICKNESS / 2)
row_height = HEX_SPACING * 0.866
pattern_x = -OVERALL_WIDTH / 2 + MARGIN + 2.5 * HEX_SPACING
pattern_y = -OVERALL_HEIGHT / 2 + MARGIN + 2 * row_height
even_rows = s3d.grid(6, 3, HEX_SPACING, 2 * row_height).move(x=pattern_x, y=pattern_y)
odd_rows = s3d.grid(5, 2, HEX_SPACING, 2 * row_height).move(x=pattern_x, y=pattern_y + row_height / 2)
even_cutters = s3d.at(s3d.copy(hex_tool), on=even_rows)
odd_cutters = s3d.at(hex_tool, on=odd_rows)
s3d.cut(plate, even_cutters, odd_cutters)
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=[(-32, -22), (32, -22), (-32, 22), (32, 22)])