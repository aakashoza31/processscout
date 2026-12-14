import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_HOLE_DIAMETER = 20.0
BASE_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
CHAMFER_DISTANCE = 0.2
MOUNT_HOLE_DIAMETER = 5.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 20.0

TOTAL_HEIGHT = BASE_THICKNESS + RIB_HEIGHT
RIB_INNER_DIAMETER = INNER_HOLE_DIAMETER + 2 * RIB_WIDTH

plate = s3d.cylinder("recessed plate", OUTER_DIAMETER, TOTAL_HEIGHT)
s3d.pocket(plate, s3d.circle(RIB_INNER_DIAMETER), depth=RIB_HEIGHT + 1, on=plate.face("top"))
s3d.hole(plate, INNER_HOLE_DIAMETER)
mount_radius = INNER_HOLE_DIAMETER / 2 + RIB_WIDTH / 2
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, mount_radius))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BASE_THICKNESS, on=plate.face("bottom"))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=45)