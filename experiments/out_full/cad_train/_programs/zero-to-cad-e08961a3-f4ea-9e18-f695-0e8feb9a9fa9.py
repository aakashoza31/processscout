import sand3d as s3d

PIVOT_RADIUS = 10
ARM_LENGTH = 80
ARM_THICKNESS = 12
OUTER_RADIUS = PIVOT_RADIUS + ARM_THICKNESS
GROOVE_WIDTH = 6
GROOVE_DEPTH = 2
GROOVE_POSITION = 30
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 60
CUTTER_DEPTH = ARM_LENGTH * 2

result = s3d.cylinder("Arm", OUTER_RADIUS * 2, ARM_LENGTH)
inner_cutter = s3d.at(s3d.cylinder("Inner cutter", PIVOT_RADIUS * 2, CUTTER_DEPTH), rx=90, y=0, z=ARM_LENGTH / 2)
s3d.cut(result, inner_cutter)
groove_cutter = s3d.at(s3d.cylinder("Groove cutter", (OUTER_RADIUS - GROOVE_DEPTH) * 2, GROOVE_WIDTH), rx=90, y=0, z=GROOVE_POSITION + GROOVE_WIDTH / 2)
s3d.cut(result, groove_cutter)
mount_cutter = s3d.at(s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIAMETER, CUTTER_DEPTH), rx=90, y=0, z=MOUNT_HOLE_OFFSET)
s3d.cut(result, mount_cutter)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="all", angle=30)