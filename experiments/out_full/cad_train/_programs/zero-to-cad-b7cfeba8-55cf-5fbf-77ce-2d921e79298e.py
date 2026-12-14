import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_LENGTH = 60.0
BLOCK_HEIGHT = 30.0
SHOULDER_RADIUS = 10.0
SHOULDER_HEIGHT = 12.0
BEARING_HOLE_DIAMETER = 22.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_MARGIN = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0

base = s3d.box("Base", OUTER_WIDTH, OUTER_LENGTH, BLOCK_HEIGHT)
s3d.hole(base, BEARING_HOLE_DIAMETER)
s3d.pocket(base, s3d.circle(2 * (SHOULDER_RADIUS + FILLET_RADIUS)), depth=FILLET_RADIUS, on=base.face("top"))
mount_dx = OUTER_WIDTH / 2 - MOUNT_MARGIN
mount_dy = OUTER_LENGTH / 2 - MOUNT_MARGIN
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-mount_dx,-mount_dy),(-mount_dx,mount_dy),(mount_dx,-mount_dy),(mount_dx,mount_dy)])
rib_length = OUTER_LENGTH - 2 * MOUNT_MARGIN
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-RIB_SPACING/2, z=BLOCK_HEIGHT)
rib2 = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=RIB_SPACING/2, z=BLOCK_HEIGHT)
s3d.join(base, rib, rib2)