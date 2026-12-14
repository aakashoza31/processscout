import sand3d as s3d

DIAMETER = 50.75
LENGTH = 215.9
BARREL_LENGTH = 140.0
SHAFT_LENGTH = LENGTH - BARREL_LENGTH
SHAFT_DIAMETER = 22.5

barrel = s3d.at(s3d.cylinder("barrel", DIAMETER, BARREL_LENGTH), rx=-90, y=-LENGTH / 2)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH), rx=-90, y=-LENGTH / 2 + BARREL_LENGTH)
s3d.join(barrel, shaft)