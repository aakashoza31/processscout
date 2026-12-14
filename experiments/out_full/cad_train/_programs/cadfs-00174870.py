import sand3d as s3d

BAR_HALF_LENGTH = 39.5
BAR_HALF_WIDTH = 4.5
PLATE_THICKNESS = 1
HOLE_RADIUS = 1.5

plate = s3d.extrude("CapsulePlate", s3d.slot(2 * BAR_HALF_LENGTH + 2 * BAR_HALF_WIDTH, 2 * BAR_HALF_WIDTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-BAR_HALF_LENGTH, 0), (0, 0), (BAR_HALF_LENGTH, 0)])