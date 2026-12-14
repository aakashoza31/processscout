import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
POCKET_HEIGHT = 15.0
SENSOR_FILLET_RADIUS = 2.0

arm = s3d.box("Arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
pocket_frame = s3d.Frame((0, ARM_THICKNESS / 2, POCKET_HEIGHT), normal=(0, -1, 0), up=(0, 0, 1))
sensor_frame = s3d.Frame((POCKET_WIDTH / 2 - SENSOR_FILLET_RADIUS, ARM_THICKNESS / 2, POCKET_HEIGHT + SENSOR_FILLET_RADIUS), normal=(0, -1, 0), up=(0, 0, 1))
s3d.pocket(arm, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH + ARM_THICKNESS, on=pocket_frame)
s3d.hole(arm, SENSOR_FILLET_RADIUS * 2, depth=POCKET_DEPTH + ARM_THICKNESS, on=sensor_frame)