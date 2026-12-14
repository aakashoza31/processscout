import sand3d as s3d
HALF_SIDE = 15.0
CORNER_RADIUS = 5.0
PLATE_THICKNESS = 5.0
OFFSET_DISTANCE = 25.0
plate = s3d.extrude("Rounded square plate", s3d.rect(2 * HALF_SIDE, 2 * HALF_SIDE, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.at(plate, z=OFFSET_DISTANCE)
