import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
PILOT_HOLE_DIAMETER = 8.0
CHAMFER_LEN = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0
FILLET_RADIUS = 0.3

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
rim_profile = s3d.circle(OUTER_DIAMETER)
rim = s3d.extrude("raised annular rib", rim_profile, RIB_HEIGHT, on=plate.face("top"))
s3d.cut(rim, s3d.extrude("inner rim cutter", s3d.circle(OUTER_DIAMETER - 2 * RIB_WIDTH), RIB_HEIGHT + 2, on=plate.face("top").offset(-1)))
s3d.join(plate, rim)
s3d.chamfer(plate, CHAMFER_LEN, edges="top")
s3d.hole(plate, PILOT_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")