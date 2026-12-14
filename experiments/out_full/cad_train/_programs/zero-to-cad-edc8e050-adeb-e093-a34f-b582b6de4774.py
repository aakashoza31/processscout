import sand3d as s3d
GEAR_HEIGHT = 12
GEAR_RADIUS = 40
PROTRUSION_WIDTH = 16
PROTRUSION_DEPTH = 6
SHAFT_DIAMETER = 8
TOOTH_COUNT = 20
TOOTH_WIDTH = 4
TOOTH_DEPTH = 3

gear = s3d.cylinder("Gear", GEAR_RADIUS * 2, GEAR_HEIGHT)
protrusion = s3d.at(s3d.box("protrusion", PROTRUSION_WIDTH, PROTRUSION_DEPTH, GEAR_HEIGHT), x=GEAR_RADIUS - PROTRUSION_WIDTH / 2)
s3d.join(gear, protrusion)
slots = s3d.at(s3d.box("radial cut", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_HEIGHT + GEAR_HEIGHT / 2), z=-GEAR_HEIGHT / 4, on=s3d.ring(TOOTH_COUNT, GEAR_RADIUS - TOOTH_DEPTH / 2))
s3d.cut(gear, slots)
s3d.hole(gear, SHAFT_DIAMETER)