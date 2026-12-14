import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
EDGE_MARGIN = 5.0
CHAMFER_SIZE = 1.0
SLAT_WIDTH = 3.0
SLAT_HEIGHT = 12.0
SLAT_SPACING_X = 10.0
SLAT_SPACING_Y = 15.0

plate_profile = s3d.spline([(-42.26, -27.05), (42.26, -27.05), (47.9, 0), (42.26, 27.05), (-42.26, 27.05), (-47.9, 0), (-42.26, -27.05)])
plate = s3d.extrude("Plate", plate_profile, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
s3d.pocket(plate, s3d.rect(SLAT_WIDTH, SLAT_HEIGHT), depth=PLATE_THICKNESS, on=s3d.grid(7, 3, SLAT_SPACING_X, SLAT_SPACING_Y).move(x=-30, y=-19.14))