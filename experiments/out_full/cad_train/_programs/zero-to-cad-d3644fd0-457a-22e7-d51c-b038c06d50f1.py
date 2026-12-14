import sand3d as s3d

HUB_RADIUS = 30.0
HUB_HEIGHT = 15.0
TOOTH_HEIGHT = 10.0
TOOTH_WIDTH = 5.0
NUM_TEETH = 20
KEY_WIDTH = 8.0
KEY_DEPTH = 80.0
CHAMFER_DIST = 1.0

gear = s3d.at(s3d.cylinder("Gear", HUB_RADIUS * 2, HUB_HEIGHT), z=HUB_HEIGHT / 2)
tooth = s3d.at(s3d.box("tooth", TOOTH_HEIGHT, TOOTH_WIDTH, HUB_HEIGHT), x=HUB_RADIUS - TOOTH_HEIGHT / 2, y=-TOOTH_WIDTH / 2, z=0)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0))
s3d.join(gear, teeth)