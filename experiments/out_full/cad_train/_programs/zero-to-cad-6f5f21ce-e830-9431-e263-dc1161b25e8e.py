import sand3d as s3d

GEAR_DIAMETER = 80.0
GEAR_THICKNESS = 12.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 5.0
TOOTH_WIDTH = 4.0
TOOTH_HEIGHT = 6.0
NUMBER_OF_TEETH = 20

gear = s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_THICKNESS)
s3d.hole(gear, HUB_DIAMETER, depth=GEAR_THICKNESS - HUB_HEIGHT, on=(0, 0, GEAR_THICKNESS))
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=-HUB_HEIGHT)
s3d.join(gear, hub)
tooth_space = s3d.box("tooth space", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_THICKNESS)
tooth_spaces = s3d.at(tooth_space, on=s3d.ring(NUMBER_OF_TEETH, GEAR_DIAMETER / 2 - TOOTH_HEIGHT / 2))
s3d.cut(gear, tooth_spaces)