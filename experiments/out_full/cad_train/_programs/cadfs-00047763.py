import sand3d as s3d

PLATE_THICKNESS = 3.175
HOLE_RADIUS = 2.8
LARGE_HOLE_RADIUS = 9.0

# Measured outline vertices, rounded to 0.01 mm, in counterclockwise order.
OUTLINE = [(28.67, 239.67), (138.37, 239.67), (221.89, 95.00), (167.05, 0.00), (0.00, 0.00), (-54.85, 95.00)]
# Measured mounting-hole centres, rounded to 0.01 mm, in the original plate coordinates.
MOUNTING_HOLES = [(16.42, 9.00), (150.63, 9.00), (205.89, 104.72), (138.79, 220.95), (-38.85, 104.72), (28.26, 220.95)]
# Centre of the larger lower aperture, rounded to 0.01 mm.
LARGE_HOLE = (33.52, 35.52)

plate = s3d.extrude("Plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=MOUNTING_HOLES)
s3d.hole(plate, LARGE_HOLE_RADIUS * 2, on=LARGE_HOLE)
s3d.transform(plate, x=-83.5225, y=-119.8335)