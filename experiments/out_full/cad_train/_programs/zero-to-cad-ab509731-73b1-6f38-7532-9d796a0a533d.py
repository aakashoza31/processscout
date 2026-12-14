import sand3d as s3d

OUTER_DIAMETER = 80
HUB_DIAMETER = 40
HUB_HEIGHT = 6
RIM_HEIGHT = 4
TOOTH_HEIGHT = 8
TOOTH_WIDTH = 5
NUMBER_OF_TEETH = 20
BORE_DIAMETER = 12
TRANSITION_CHAMFER = 1.0
TOOTH_CHAMFER = 0.5

body = s3d.cylinder("hub and rim", HUB_DIAMETER, HUB_HEIGHT)
lower_rim = s3d.at(s3d.cylinder("lower rim", OUTER_DIAMETER, RIM_HEIGHT - TRANSITION_CHAMFER), z=HUB_HEIGHT)
upper_rim = s3d.at(s3d.cone("rim bevel", OUTER_DIAMETER, TRANSITION_CHAMFER, d2=OUTER_DIAMETER - 2 * TRANSITION_CHAMFER), z=HUB_HEIGHT + RIM_HEIGHT - TRANSITION_CHAMFER)
s3d.join(body, lower_rim, upper_rim)
tooth = s3d.chamfer(s3d.box("tooth", TOOTH_WIDTH, HUB_HEIGHT, TOOTH_HEIGHT), TOOTH_CHAMFER)
teeth = s3d.at(tooth, z=(TOOTH_HEIGHT - HUB_HEIGHT) / 2, on=s3d.ring(NUMBER_OF_TEETH, OUTER_DIAMETER / 2))
s3d.join(body, teeth)
s3d.hole(body, BORE_DIAMETER)