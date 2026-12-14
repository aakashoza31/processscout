import sand3d as s3d

MODULE = 2.0
NUM_TEETH = 16
GEAR_HEIGHT = 12.0
HELIX_ANGLE_DEG = 15.0
HUB_DIAMETER = 30.0
KNURL_PITCH = 5.0
KNURL_DEPTH = 1.0
KNURL_WIDTH = 2.0

hub = s3d.cylinder("hub", HUB_DIAMETER, GEAR_HEIGHT)
ribs = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_DEPTH, GEAR_HEIGHT), on=s3d.ring(18, HUB_DIAMETER / 2 + KNURL_DEPTH / 2), z=GEAR_HEIGHT / 2)
s3d.join(hub, ribs)