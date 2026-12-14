import sand3d as s3d

PLATE_WIDTH = 11.0
PLATE_HEIGHT = 4.45
PLATE_THICKNESS = 0.375

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)

# Hole centers relative to the plate center, rounded to 0.01 mm from the source pattern.
LARGE_HOLE_CENTERS = [(-5.0, -1.12), (-5.0, 0.88), (4.5, -1.12), (4.5, 0.88)]
SMALL_HOLE_CENTERS = [(-1.78, -1.12), (-1.78, 0.88), (0.72, -1.12), (0.72, 0.88)]
s3d.hole(plate, 0.25, on=LARGE_HOLE_CENTERS)
s3d.hole(plate, 0.13, on=SMALL_HOLE_CENTERS)