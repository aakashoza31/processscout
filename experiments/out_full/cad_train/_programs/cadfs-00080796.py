import sand3d as s3d

PLATE_THICKNESS = 3.5
HOLE_RADIUS = 1.5
HOLE_Y = -62.08

# The six measured vertices of the plate perimeter, rounded to 0.01 mm, in sketch order.
OUTLINE = [(-86.54, 50.12), (0.13, 100.00), (86.67, 49.88), (86.54, -50.12), (-0.13, -100.00), (-86.67, -49.88)]

plate = s3d.extrude("Plate", s3d.poly(OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, HOLE_Y))