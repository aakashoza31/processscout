import sand3d as s3d

SHEET_SIZE = 80.0
SHEET_THICKNESS = 5.0
STAR_POINTS = 5
STAR_OUTER_RADIUS = 30.0
STAR_INNER_RADIUS_RATIO = 0.5
STAR_LAYERS = 2
STAR_SPACING = 4.0
CHAMFER_DISTANCE = 1.0

sheet = s3d.box("Sheet", SHEET_SIZE, SHEET_SIZE, SHEET_THICKNESS)
s3d.chamfer(sheet, CHAMFER_DISTANCE, edges="top")
# Alternating outer and inner vertices of the five-point star, rounded to 0.01 mm.
STAR_OUTLINE = [(30, 0), (12.14, 8.82), (9.27, 28.53), (-4.64, 14.27), (-24.27, 17.63), (-15, 0), (-24.27, -17.63), (-4.64, -14.27), (9.27, -28.53), (12.14, -8.82)]
star = s3d.poly(STAR_OUTLINE)
cutter = s3d.at(s3d.extrude("Star cutter", star, SHEET_THICKNESS + 2 * CHAMFER_DISTANCE), z=-CHAMFER_DISTANCE)
s3d.cut(sheet, cutter)