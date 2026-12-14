import sand3d as s3d

TOOTH_COUNT = 12
GEAR_ROOT_RADIUS = 20.0
GEAR_OUTER_RADIUS = 28.0
SHAFT_RADIUS = 10.0
GEAR_THICKNESS = 20.0
SHAFT_LENGTH = 50.0

gear = s3d.gear("Gear", teeth=TOOTH_COUNT, module=(GEAR_OUTER_RADIUS - GEAR_ROOT_RADIUS) / 2, width=GEAR_THICKNESS, bore=0)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=GEAR_THICKNESS)
s3d.join(gear, shaft)