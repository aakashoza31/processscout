import sand3d as s3d

HUB_RADIUS = 30
HUB_HEIGHT = 20
SLOT_WIDTH = 8
ARM_LENGTH = 40
ARM_WIDTH = 12
ARM_THICKNESS = 20
VENT_RADIUS = 3
VENT_ROWS = 2
VENT_COLS = 4
VENT_SPACING = 10
OVERLAP = 2

hub = s3d.cylinder("Part", HUB_RADIUS * 2, HUB_HEIGHT)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, HUB_RADIUS * 2, HUB_HEIGHT * 1.2), y=-HUB_RADIUS, z=-HUB_HEIGHT * 1.2 / 2)
s3d.cut(hub, slot)

arm_center_x = HUB_RADIUS + ARM_LENGTH / 2 - OVERLAP
arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
arms = s3d.at(arm, on=s3d.ring(4, arm_center_x), z=0)
s3d.join(hub, arms)

s3d.hole(hub, VENT_RADIUS * 2, depth=HUB_HEIGHT + ARM_THICKNESS + 2 * VENT_RADIUS,
         on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING).move(x=-HUB_RADIUS + VENT_SPACING + VENT_SPACING / 2, y=-HUB_RADIUS + VENT_SPACING + VENT_SPACING / 2))