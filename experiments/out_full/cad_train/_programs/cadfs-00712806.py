import sand3d as s3d
PLATE_WIDTH = 2 * 48.19
PLATE_HEIGHT = 2 * 17.19
PLATE_THICKNESS = 3.0
PLATE_OFFSET = 25.0
HOLE_DIAMETERS = (2 * 11.0, 2 * 11.075, 2 * 11.15)

# Hole centres along the plate centreline, in source order; these positions are intentionally uneven.
HOLE_CENTRES = [(-28.1, 0), (-2.03, 0), (24.84, 0)]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
for centre, diameter in zip(HOLE_CENTRES, HOLE_DIAMETERS):
    s3d.hole(plate, diameter, on=centre)