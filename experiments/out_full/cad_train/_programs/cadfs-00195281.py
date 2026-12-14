import sand3d as s3d

PLATE_RADIUS = 609.6
CENTER_OPENING_RADIUS = 44.9961
THICKNESS = 6.35
SMALL_HOLE_RADIUS = 4.826
INNER_HOLE_RADIUS = 3.175
INNER_HOLE_CIRCLE_RADIUS = 54.991

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, THICKNESS)
s3d.hole(plate, CENTER_OPENING_RADIUS * 2)
# Measured small-hole centres in mm, rounded to 0.01; grouped as sketch regions.
OUTER_NORTH = [(-40.14, 582.82), (42.41, 582.66), (-440.50, 383.73), (-382.02, 441.99), (-582.82, -40.14), (-582.66, 42.41), (-383.73, -440.50), (-441.99, -382.02), (40.14, -582.82), (-42.41, -582.66)]
OUTER_SOUTH = [(440.50, -383.73), (382.02, -441.99), (582.82, 40.14), (582.66, -42.41), (383.73, 440.50), (441.99, 382.02)]
INNER_WEST = [(-133.36, 76.57), (-124.88, 126.57), (-76.59, 136.76), (-148.45, -40.16), (-177.80, 1.20), (-150.86, 42.55), (-76.57, -133.36), (-126.57, -124.88), (-136.76, -76.59), (40.16, -148.45)]
INNER_EAST_A = [(-1.20, -177.80), (-42.55, -150.86), (133.36, -76.57), (124.88, -126.57), (76.59, -136.76), (148.45, 40.16), (177.80, -1.20), (150.86, -42.55), (76.57, 133.36), (126.57, 124.88), (136.76, 76.59)]
INNER_EAST_B = [(42.55, 150.86), (-40.16, 148.45), (1.20, 177.80)]
BOLT_HOLE_CENTRES = [(0.0, 54.99), (-47.62, 27.50), (-47.62, -27.50), (0.0, -54.99), (47.62, 27.50), (47.62, -27.50)]
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in OUTER_NORTH])
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in OUTER_SOUTH])
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in INNER_WEST])
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in INNER_EAST_A])
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in INNER_EAST_B])
s3d.hole(plate, INNER_HOLE_RADIUS * 2, on=[s3d.Frame((x, y, 0)) for x, y in BOLT_HOLE_CENTRES])