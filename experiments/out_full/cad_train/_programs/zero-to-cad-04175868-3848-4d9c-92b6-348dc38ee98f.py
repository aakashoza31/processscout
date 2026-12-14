import sand3d as s3d

HUB_RADIUS = 20.0
THICKNESS = 10.0
ARM_LENGTH = 30.0
ARM_WIDTH_START = 12.0
ARM_WIDTH_END = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
POCKET_RADIUS = 4.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_OFFSET = 8.0

hub = s3d.cylinder("Result", HUB_RADIUS * 2, THICKNESS)
arm = s3d.loft("arm", s3d.at(s3d.rect(ARM_WIDTH_START, ARM_WIDTH_START), x=HUB_RADIUS, z=0), s3d.at(s3d.rect(ARM_WIDTH_END, ARM_WIDTH_END), x=HUB_RADIUS + ARM_LENGTH, z=THICKNESS))
arms = s3d.at(arm, on=s3d.ring(4, 0))
s3d.join(hub, arms)