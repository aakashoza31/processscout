import sand3d as s3d

HUB_DIAMETER = 30.0
HUB_HEIGHT = 12.0
ARM_LENGTH = 40.0
ARM_WIDTH_OUTER = 20.0
ARM_THICKNESS = HUB_HEIGHT
ARM_OVERLAP = 1.0
POCKET_OFFSET = 10.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 8.0
SET_SCREW_DIAMETER = 3.0
CLEARANCE_HOLE_DIAMETER = 6.0

hub_radius = HUB_DIAMETER / 2
pocket_distance = hub_radius + POCKET_OFFSET
hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
arm = s3d.extrude("arm", s3d.poly([(hub_radius - ARM_OVERLAP, -ARM_THICKNESS / 2), (hub_radius - ARM_OVERLAP + ARM_LENGTH, -ARM_WIDTH_OUTER / 2), (hub_radius - ARM_OVERLAP + ARM_LENGTH, ARM_WIDTH_OUTER / 2), (hub_radius - ARM_OVERLAP, ARM_THICKNESS / 2)]), ARM_THICKNESS)
arms = s3d.at(arm, on=s3d.ring(4, 0))
result = s3d.join(hub, arms)
s3d.hole(result, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, pocket_distance))
s3d.pocket(result, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.ring(4, pocket_distance).move(z=HUB_HEIGHT))