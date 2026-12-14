import sand3d as s3d

OUTER_RADIUS = 494.87
CORNER_COORDINATE = 349.93
THICKNESS = 25.4
HOLE_RADIUS = 3.175
HOLE_SEGMENTS = 32

# Bounding-box-centred outline points, rounded to 0.01 mm from the source sketch.
plate = s3d.extrude("Plate", s3d.poly([(247.43, 72.47), (102.49, -277.45), (-247.43, -422.40), (102.49, 422.40)]), THICKNESS)
# The six through-hole centers are the source sketch centers translated to this same centered coordinate system, rounded to 0.01 mm.
HOLE_CENTERS = [(-205.36, -391.22), (50.70, -285.16), (110.20, -225.66), (216.26, 30.40), (216.26, 114.55), (110.20, 370.10)]
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)