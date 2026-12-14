import sand3d as s3d

DISC_RADIUS = 45.0
DISC_THICKNESS = 10.0
BORE_DIAMETER = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
CHAMFER_DIST = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_RADIUS = 30.0
NUMBER_OF_MOUNT_HOLES = 4
BALANCE_HOLE_DIAMETER = 3.0
BALANCE_HOLE_RADIUS = 38.0
NUMBER_OF_BALANCE_HOLES = 8

disc = s3d.cylinder("Parametric disc", DISC_RADIUS * 2, DISC_THICKNESS)
rib = s3d.extrude("raised annular rib", s3d.circle(DISC_RADIUS * 2), RIB_HEIGHT, on=disc.face("top"))
rib_cutter = s3d.extrude("rib inner cutter", s3d.circle((DISC_RADIUS - RIB_WIDTH) * 2), RIB_HEIGHT, on=disc.face("top"))
rib = s3d.cut(rib, rib_cutter)
s3d.join(disc, rib)
s3d.hole(disc, BORE_DIAMETER)
s3d.hole(disc, MOUNTING_HOLE_DIAMETER, on=s3d.ring(NUMBER_OF_MOUNT_HOLES, MOUNTING_HOLE_RADIUS))
s3d.hole(disc, BALANCE_HOLE_DIAMETER, on=s3d.ring(NUMBER_OF_BALANCE_HOLES, BALANCE_HOLE_RADIUS))
s3d.chamfer(disc, CHAMFER_DIST, edges="top")