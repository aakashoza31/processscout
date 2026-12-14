import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 60.0
HUB_HEIGHT = 30.0
RIM_THICKNESS = 5.0
RIM_HEIGHT = 10.0
PAD_DIAMETER = 30.0
PAD_DEPTH = 5.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 5.0

hub = s3d.cylinder("Part", HUB_DIAMETER, HUB_HEIGHT)
rim = s3d.at(s3d.cylinder("Rim", HUB_DIAMETER + 2 * RIM_THICKNESS, RIM_HEIGHT), z=HUB_HEIGHT)
part = s3d.join(hub, rim)
s3d.pocket(part, s3d.circle(PAD_DIAMETER), depth=PAD_DEPTH, on=part.face("top"))
keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, HUB_HEIGHT), x=HUB_DIAMETER / 2 - KEYWAY_DEPTH / 2)
s3d.cut(part, keyway)
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=HUB_HEIGHT + RIM_HEIGHT, on=s3d.ring(4, PAD_DIAMETER / 2 - MOUNT_HOLE_OFFSET))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="Keyway.side")