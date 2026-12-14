import sand3d as s3d

HUB_RADIUS = 20.0
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
THICKNESS = 8.0
NUM_ARMS = 3
BOLT_HOLE_DIA = 4.0
BOLT_OFFSET_RADIUS = 30.0
NUM_BOLT_HOLES = 6
PIN_DIA = 3.0
PIN_HEIGHT = 5.0
PIN_SPACING = 10.0
NUM_PINS_PER_ARM = 2
CHAMFER_DIST = 0.5
OVERLAP = 0.5

arm_center_radius = HUB_RADIUS + ARM_LENGTH / 2 - OVERLAP
result = s3d.cylinder("hub", HUB_RADIUS * 2, THICKNESS)
arms = s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, THICKNESS), on=s3d.ring(NUM_ARMS, arm_center_radius))
result = s3d.join(result, arms)
s3d.hole(result, BOLT_HOLE_DIA, on=s3d.ring(NUM_BOLT_HOLES, BOLT_OFFSET_RADIUS))
pin_a = s3d.at(s3d.cylinder("pin", PIN_DIA, PIN_HEIGHT), on=s3d.ring(NUM_ARMS, HUB_RADIUS + PIN_SPACING / 2).move(z=THICKNESS))
pin_b = s3d.at(s3d.cylinder("pin", PIN_DIA, PIN_HEIGHT), on=s3d.ring(NUM_ARMS, HUB_RADIUS + PIN_SPACING * 1.5).move(z=THICKNESS))
result = s3d.join(result, pin_a, pin_b)
s3d.chamfer(result, CHAMFER_DIST, angle=45)