import sand3d as s3d
OUTER_HALF_X = 114.3
OUTER_HALF_Y = 101.6
CORNER_RADIUS = 12.7
THICKNESS = 12.7
CENTER_HOLE_RADIUS = 90.4875
MOUNT_HOLE_DIAMETER = 6.35
MOUNT_X = 88.9
MOUNT_Y = 76.2
plate = s3d.extrude("rounded_plate", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, r=CORNER_RADIUS), THICKNESS, both=True)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_X, 2 * MOUNT_Y))
s3d.at(plate, z=THICKNESS / 2)