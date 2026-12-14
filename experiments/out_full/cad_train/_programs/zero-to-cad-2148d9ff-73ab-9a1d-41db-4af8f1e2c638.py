import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 5.0
ADJUSTER_DIAMETER = 12.0
ADJUSTER_LENGTH = 30.0
ADJUSTER_HOLE_DIAMETER = 5.0
CHAMFER_DIST = 0.5

plate = s3d.box("Adjuster plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
adjuster = s3d.at(s3d.cylinder("adjuster", ADJUSTER_DIAMETER, ADJUSTER_LENGTH), x=BASE_LENGTH / 4)
s3d.join(plate, adjuster)
s3d.hole(plate, ADJUSTER_HOLE_DIAMETER, on=(BASE_LENGTH / 4, 0))
s3d.cut(plate, s3d.at(s3d.box("slot cutter", SLOT_WIDTH, BASE_THICKNESS * 1.5, BASE_THICKNESS + 2 * CHAMFER_DIST), x=-BASE_LENGTH / 4, z=-CHAMFER_DIST))
s3d.chamfer(plate, CHAMFER_DIST, angle=1.0)