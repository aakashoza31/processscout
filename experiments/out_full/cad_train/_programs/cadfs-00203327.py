import sand3d as s3d

THICKNESS = 2.5
CORNER_RADIUS = 5.0
HOLE_RADIUS = 1.5
HOLE_CENTERS_Y = [27.5, 7.5, -28.0]
OUTLINE = [(-14.0, 35.0), (14.0, 35.0), (14.0, 10.0), (25.0, 10.0), (25.0, -35.0), (-25.0, -35.0), (-25.0, 10.0), (-14.0, 10.0)]

plate = s3d.extrude("Plate", s3d.poly(OUTLINE, fillet=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(0, y) for y in HOLE_CENTERS_Y])