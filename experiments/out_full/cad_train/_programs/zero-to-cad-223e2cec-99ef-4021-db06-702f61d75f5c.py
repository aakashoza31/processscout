import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
STAR_OUTER_RADIUS = 20.0
STAR_INNER_RADIUS = 10.0
STAR_POINTS_COUNT = 5
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 3.0
HOLE_ROWS = 2
HOLE_COLUMNS = 5
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 14.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
# Alternating outer and inner vertices of the five-point star, rounded to 0.01 mm.
STAR_OUTLINE = [(20.00, 0.00), (8.09, 5.88), (6.18, 19.02), (-3.09, 9.51), (-16.18, 11.76), (-10.00, 0.00), (-16.18, -11.76), (-3.09, -9.51), (6.18, -19.02), (8.09, -5.88)]
star_tool = s3d.extrude("star cutter", s3d.poly(STAR_OUTLINE), PLATE_THICKNESS * 3, both=True)
s3d.cut(plate, s3d.at(star_tool, z=PLATE_THICKNESS / 2))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=80)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=0))
rib_offset_y = PLATE_WIDTH / 2 - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((0, rib_offset_y, PLATE_THICKNESS)), s3d.Frame((0, -rib_offset_y, PLATE_THICKNESS))])
s3d.join(plate, ribs)