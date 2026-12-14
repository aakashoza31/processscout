import sand3d as s3d

OUTER_RADIUS = 50.8
HOLE_RADIUS = 1.5875
PLATE_THICKNESS = 6.35
PLATE_OFFSET = 25.4

plate = s3d.at(s3d.cylinder("Perforated plate", 2 * OUTER_RADIUS, PLATE_THICKNESS), z=PLATE_OFFSET - PLATE_THICKNESS / 2)

s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(49, 47.625))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(48, 43.18))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(43, 38.735))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(41, 34.29))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(39, 29.845))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(37, 25.4))