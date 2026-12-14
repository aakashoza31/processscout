import sand3d as s3d

GEAR_HEIGHT = 30.0
PITCH_RADIUS = 30.0
HUB_RADIUS = 10.0
HUB_DEPTH = 15.0
TOOTH_THICKNESS = 3.0
TOOTH_HEIGHT = 5.0
TOOTH_DEPTH = 6.0
NUM_TEETH = 30
CHAMFER_SIZE = 0.8
PIN_RADIUS = 2.0
PIN_HEIGHT = 6.0
PIN_COUNT = 4
CUTTER_EXTRA_DEPTH = GEAR_HEIGHT / 100.0

gear = s3d.cylinder("gear body", 2 * PITCH_RADIUS, GEAR_HEIGHT)
teeth = s3d.at(s3d.box("tooth", TOOTH_THICKNESS, TOOTH_HEIGHT, TOOTH_DEPTH), on=s3d.ring(NUM_TEETH, PITCH_RADIUS))
s3d.join(gear, teeth)
hub_cutter = s3d.at(s3d.cylinder("hub cutter", 2 * HUB_RADIUS, HUB_DEPTH + CUTTER_EXTRA_DEPTH), z=-CUTTER_EXTRA_DEPTH / 2)
s3d.cut(gear, hub_cutter)