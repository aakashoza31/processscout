import sand3d as s3d

HUB_WIDTH = 40.0
CORNER_RADIUS = 5.0
ARM_LENGTH = 30.0
ARM_WIDTH = 15.0
THICKNESS = 10.0
SOCKET_DIAMETER = 20.0
INSERT_DIAM = 5.0
MOUNT_HOLE_DIAM = 4.0
POCKET_DEPTH = 2.0
POCKET_MARGIN = 8.0
RIB_WIDTH = 4.0
RIB_DEPTH = 1.5
CABLE_SLOT_WIDTH = 8.0
CABLE_SLOT_LENGTH = 20.0
CABLE_SLOT_DEPTH = 3.0

ARM_SPAN = HUB_WIDTH + 2 * ARM_LENGTH
OUTER_RADIUS = HUB_WIDTH / 2
CUTTER_EXTRA = THICKNESS + 2.0
POCKET_WIDTH = HUB_WIDTH - POCKET_MARGIN
RIB_OFFSET = HUB_WIDTH / 2 + ARM_LENGTH / 2
RIB_LENGTH = ARM_WIDTH - 2
INSERT_OFFSET = HUB_WIDTH / 2 + ARM_LENGTH
MOUNT_OFFSET = HUB_WIDTH / 2 - 10
CABLE_SLOT_CENTER_Y = HUB_WIDTH / 2 + ARM_LENGTH - CABLE_SLOT_LENGTH / 2

base = s3d.extrude("Cross plate", s3d.rect(HUB_WIDTH, HUB_WIDTH, r=CORNER_RADIUS), THICKNESS)
horizontal = s3d.at(s3d.box("Horizontal arm", ARM_SPAN, ARM_WIDTH, THICKNESS))
vertical = s3d.at(s3d.box("Vertical arm", ARM_WIDTH, ARM_SPAN, THICKNESS))
s3d.join(base, horizontal, vertical)
s3d.hole(base, SOCKET_DIAMETER)
s3d.hole(base, INSERT_DIAM, on=s3d.ring(4, INSERT_OFFSET, start=0, angle=360).turn(rz=90))
s3d.hole(base, MOUNT_HOLE_DIAM, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_WIDTH)
s3d.pocket(base, pocket_profile, depth=POCKET_DEPTH, on=base.face("top"))
rib_tool = s3d.extrude("Underside rib recess", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_DEPTH)
rib_frames = s3d.ring(4, RIB_OFFSET, start=0, angle=360).turn(rz=90)
s3d.cut(base, s3d.at(rib_tool, on=rib_frames))
cable_profile = s3d.rect(CABLE_SLOT_WIDTH, CABLE_SLOT_LENGTH)
s3d.pocket(base, cable_profile, depth=CABLE_SLOT_DEPTH, on=base.face("top").move(y=CABLE_SLOT_CENTER_Y))