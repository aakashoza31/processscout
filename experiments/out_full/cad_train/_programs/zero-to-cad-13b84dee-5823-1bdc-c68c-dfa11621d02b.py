import sand3d as s3d
HUB_DIAMETER = 30.0
HUB_HEIGHT = 15.0
ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
ARM_THICKNESS = HUB_HEIGHT
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
NUM_HOLES = 3
FILLET_RADIUS = 2.0
MARGIN = 5.0
OVERLAP = 2.0

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.fillet(hub, FILLET_RADIUS, edges="top")
arm_offset = HUB_DIAMETER / 2 + ARM_LENGTH / 2 - OVERLAP
arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
arms = s3d.at(arm, on=s3d.ring(4, arm_offset))
s3d.join(hub, arms)
hole_offset_1 = HUB_DIAMETER / 2 + HOLE_SPACING
hole_offset_2 = HUB_DIAMETER / 2 + 2 * HOLE_SPACING
hole_offset_3 = HUB_DIAMETER / 2 + 3 * HOLE_SPACING
hole_frames = s3d.ring(4, hole_offset_1) + s3d.ring(4, hole_offset_2) + s3d.ring(4, hole_offset_3)
s3d.hole(hub, HOLE_DIAMETER, on=hole_frames.move(z=HUB_HEIGHT / 2))