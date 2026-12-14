import sand3d as s3d
import math

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 20.0
CONE_RATIO = 0.6
HUB_DIAMETER = 30.0
HUB_LENGTH = 15.0
STEP_DIAMETER = 45.0
STEP_LENGTH = 10.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 5.0
KNURL_PITCH = 6.0
KNURL_HEIGHT = 1.5
KNURL_WIDTH = 2.0
CHAMFER_SIZE = 0.8

GEAR_BASE_RADIUS = GEAR_DIAMETER / 2
GEAR_TOP_RADIUS = GEAR_BASE_RADIUS - GEAR_THICKNESS * math.tan(math.radians(-math.degrees(math.atan((GEAR_BASE_RADIUS - GEAR_BASE_RADIUS * CONE_RATIO) / GEAR_THICKNESS))))
NUM_AXIAL = int(GEAR_THICKNESS / KNURL_PITCH) + 1
NUM_CIRC = int((2 * math.pi * GEAR_BASE_RADIUS) / KNURL_PITCH)

gear = s3d.cone("Gear body", GEAR_DIAMETER, GEAR_THICKNESS, d2=2 * GEAR_TOP_RADIUS)
step = s3d.cylinder("Step hub", STEP_DIAMETER, STEP_LENGTH)
main_hub = s3d.at(s3d.cylinder("Main hub", HUB_DIAMETER, HUB_LENGTH), z=STEP_LENGTH)
s3d.join(step, main_hub)
s3d.join(gear, step)
keyway = s3d.at(s3d.box("Keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, STEP_LENGTH + HUB_LENGTH), z=0)
s3d.cut(gear, keyway)
s3d.chamfer(gear, CHAMFER_SIZE, angle=1)
knurls = []
for z_index in range(NUM_AXIAL):
    frames = s3d.ring(NUM_CIRC, GEAR_BASE_RADIUS + KNURL_HEIGHT / 2).move(z=z_index * KNURL_PITCH)
    knurls.extend(s3d.at(s3d.box("Knurl", KNURL_WIDTH, KNURL_WIDTH, KNURL_HEIGHT), on=frames))
s3d.join(gear, knurls)