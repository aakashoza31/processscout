import sand3d as s3d

HUB_DIAMETER = 60
HUB_LENGTH = 30
SHAFT_DIAMETER = 20
RIB_WIDTH = 5
RIB_HEIGHT = 8
RIB_THICKNESS = 3
RIB_COUNT = 8
KEY_WIDTH = 8
KEY_LENGTH = 15
KEY_DEPTH = 5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 20

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH)
s3d.hole(hub, SHAFT_DIAMETER)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, HUB_DIAMETER / 2 + RIB_THICKNESS / 2))
s3d.join(hub, ribs)
keyway = s3d.box("keyway cutter", KEY_DEPTH + HUB_DIAMETER, KEY_WIDTH, KEY_LENGTH)
keyway = s3d.at(keyway, x=(HUB_DIAMETER / 2 + RIB_THICKNESS - KEY_DEPTH / 2), z=RIB_THICKNESS / 2 - KEY_LENGTH / 2)
s3d.cut(hub, keyway)
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((0, 0, MOUNT_HOLE_SPACING / 2), normal=(0, 1, 0)), s3d.Frame((0, 0, -MOUNT_HOLE_SPACING / 2), normal=(0, 1, 0))])