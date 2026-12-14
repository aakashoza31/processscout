import sand3d as s3d

PLATE_RADIUS = 30.13
PLATE_DEPTH = 10.0
ARM_COUNT = 6
ARM_WIDTH = 9.0
ARM_INNER_RADIUS = 23.0
ARM_OUTER_RADIUS = 45.46
HOLE_RADIUS = 3.3
HOLE_AXIS_Y = -33.9093
HOLE_AXIS_Z = -5.0

arm_length = ARM_OUTER_RADIUS - ARM_INNER_RADIUS
arm_center_radius = (ARM_INNER_RADIUS + ARM_OUTER_RADIUS) / 2
plate = s3d.cylinder("radial_plate", 2 * PLATE_RADIUS, PLATE_DEPTH)
arms = s3d.at(s3d.box("arm", arm_length, ARM_WIDTH, PLATE_DEPTH), on=s3d.ring(ARM_COUNT, arm_center_radius))
part = s3d.join(plate, arms)