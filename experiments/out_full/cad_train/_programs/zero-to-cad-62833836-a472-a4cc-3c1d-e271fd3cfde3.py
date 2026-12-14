import sand3d as s3d

OVERALL_LENGTH = 80.0
WEB_SIZE = 30.0
ARM_WIDTH = 12.0
ARM_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DISTANCE = 1.0

ARM_EXTENSION = (OVERALL_LENGTH - WEB_SIZE) / 2.0
ARM_TOTAL_LENGTH = ARM_EXTENSION + WEB_SIZE / 2.0
OFFSET_CENTER = (WEB_SIZE / 2.0 + ARM_EXTENSION) / 2.0

plate = s3d.box("connector", WEB_SIZE, WEB_SIZE, ARM_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")
arm = s3d.at(s3d.box("arm", ARM_TOTAL_LENGTH, ARM_WIDTH, ARM_THICKNESS), x=OFFSET_CENTER)
arms = s3d.at(arm, on=s3d.ring(4, 0))
s3d.join(plate, arms)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
mount_distance = WEB_SIZE / 2.0 + ARM_EXTENSION
mount_frames = s3d.ring(4, mount_distance)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))