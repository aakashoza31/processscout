import sand3d as s3d

OUTER_DIAMETER = 80.0
COLLAR_WIDTH = 20.0
BORE_DIAMETER = 30.0
FLAT_DEPTH = 10.0
GROOVE_RADIUS = 35.0
GROOVE_DEPTH = 4.0
BEVEL_DEPTH = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = 30.0

collar = s3d.cylinder("Collar", OUTER_DIAMETER, COLLAR_WIDTH)
s3d.pocket(collar, s3d.circle(2 * (OUTER_DIAMETER / 2 - BEVEL_DEPTH)), depth=BEVEL_DEPTH, on=collar.face("top"))
s3d.hole(collar, BORE_DIAMETER)
flat = s3d.box("Flat cut", BORE_DIAMETER, FLAT_DEPTH, COLLAR_WIDTH / 2)
flat = s3d.at(flat, y=BORE_DIAMETER / 2 - FLAT_DEPTH / 2)
s3d.cut(collar, flat)
s3d.pocket(collar, s3d.circle(2 * GROOVE_RADIUS), depth=GROOVE_DEPTH, on=collar.face("top"))
s3d.hole(collar, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))