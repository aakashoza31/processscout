import sand3d as s3d

INNER_RADIUS = 140
OUTER_RADIUS = 171
ARM_WIDTH = 2 * 38
ARM_END_CENTER = 288
ARM_INNER_START = 166.72
RING_HALF_DEPTH = 49
ARM_NEGATIVE_DEPTH = 43
ARM_POSITIVE_DEPTH = 22

ring = s3d.at(s3d.cut(s3d.cylinder("ring", 2 * OUTER_RADIUS, 2 * RING_HALF_DEPTH), s3d.cylinder("inner opening", 2 * INNER_RADIUS, 2 * RING_HALF_DEPTH + 2)), z=0)
arm_profile = s3d.poly([(-ARM_WIDTH / 2, ARM_INNER_START), (ARM_WIDTH / 2, ARM_INNER_START), (ARM_WIDTH / 2, ARM_END_CENTER), s3d.arc(center=(0, ARM_END_CENTER), r=ARM_WIDTH / 2, start=0, end=180)])
arm = s3d.extrude("arm", arm_profile, ARM_NEGATIVE_DEPTH + ARM_POSITIVE_DEPTH)
arm = s3d.at(arm, z=RING_HALF_DEPTH - ARM_NEGATIVE_DEPTH)
arms = s3d.at(arm, on=s3d.ring(4, 0))
s3d.join(ring, arms)