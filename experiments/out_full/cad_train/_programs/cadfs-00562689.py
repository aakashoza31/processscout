import sand3d as s3d

MAJOR_RADIUS = 100
MINOR_RADIUS = 60
HOLE_RADIUS = 6
OFFSET_DISTANCE = 25
EXTRUDE_DEPTH = 25
# Measured XY centres of the four through-holes in the source sketch, rounded to 0.01 mm.
HOLE_CENTERS = [(37.05, 67.20), (-36.64, 67.20), (-38.45, -65.65), (37.78, -65.65)]

plate = s3d.extrude("Elliptical plate", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), EXTRUDE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)
