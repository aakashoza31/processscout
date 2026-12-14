import sand3d as s3d

DISK_RADIUS = 19.0
ARM_END_X = 31.5
ARM_HALF_WIDTH = 6.0
ARM_ROOT_X = 17.0
ARM_ROOT_Y = 8.49
MOUNT_SPACING = 24.0
MOUNT_HOLE_RADIUS = 3.5
CENTER_BORE_RADIUS = 6.0
HUB_RADIUS = 10.5
REAR_FLANGE_RADIUS = 17.0
PLATE_DEPTH = 6.0
HUB_DEPTH = 16.0
REAR_FLANGE_DEPTH = 6.0
EDGE_CHAMFER = 0.2

plate = s3d.at(s3d.cylinder("plate", 2 * DISK_RADIUS, PLATE_DEPTH), z=REAR_FLANGE_DEPTH)
arm_profile = s3d.poly([(ARM_ROOT_X, -ARM_ROOT_Y), (ARM_END_X, -ARM_HALF_WIDTH), (ARM_END_X, ARM_HALF_WIDTH), (ARM_ROOT_X, ARM_ROOT_Y)])
arm = s3d.at(s3d.extrude("arm", arm_profile, PLATE_DEPTH), z=REAR_FLANGE_DEPTH)
other_arm = s3d.transform(s3d.copy(arm), mirror="x")
s3d.join(plate, arm, other_arm)
front_hub = s3d.at(s3d.cylinder("front hub", 2 * HUB_RADIUS, HUB_DEPTH), z=REAR_FLANGE_DEPTH + PLATE_DEPTH)
rear_flange = s3d.tube("rear flange", 2 * REAR_FLANGE_RADIUS, 2 * HUB_RADIUS, REAR_FLANGE_DEPTH)
s3d.join(plate, front_hub, rear_flange)
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * MOUNT_SPACING).move(z=REAR_FLANGE_DEPTH + PLATE_DEPTH))
s3d.hole(plate, 2 * CENTER_BORE_RADIUS)
s3d.chamfer(plate, EDGE_CHAMFER)