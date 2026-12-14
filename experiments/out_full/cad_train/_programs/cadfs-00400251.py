import sand3d as s3d

PLATE_HALF_WIDTH = 100
PLATE_EXTENSION = 40
PLATE_WIDTH = 2 * PLATE_HALF_WIDTH + PLATE_EXTENSION
PLATE_HEIGHT = 2 * PLATE_HALF_WIDTH
PLATE_THICKNESS = 3
HOLE_RADIUS = 1.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Source sketch hole centers translated by 20 mm to center the plate; rounded to 0.01 mm.
HOLE_CENTERS = [(-40.00, 19.42), (-80.00, 20.00), (-80.00, -20.00), (-40.00, -20.58)]
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)