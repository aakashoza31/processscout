import sand3d as s3d
OUTER_RADIUS = 40.0
PLATE_THICKNESS = 8.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
HOLE_COLUMNS = 2
HOLE_ROWS = 2
# Rounded-to-0.01 mm coordinates of the centred hexagonal perimeter and its circular top arc.
OUTLINE = [(40, -6.68), (20, 27.96), s3d.arc(center=(0, 19.67), r=21.65, start=22.5, end=157.5), (-20, 27.96), (-40, -6.68), (-20, -41.32), (20, -41.32)]
plate = s3d.extrude("Plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))