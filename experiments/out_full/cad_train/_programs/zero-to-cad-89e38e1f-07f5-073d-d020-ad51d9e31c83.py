import sand3d as s3d

GEAR_DIAMETER = 80.0
GEAR_RADIUS = GEAR_DIAMETER / 2.0
GEAR_WIDTH = 12.0
BORE_DIAMETER = 15.0
NUM_TEETH = 12
TOOTH_HEIGHT = 6.0
TOOTH_WIDTH = GEAR_DIAMETER / NUM_TEETH * 0.8
CHAMFER_LEN = 0.3

gear = s3d.cylinder("gear", GEAR_DIAMETER, GEAR_WIDTH)
s3d.hole(gear, BORE_DIAMETER)
web = s3d.box("web", GEAR_DIAMETER, GEAR_WIDTH * 0.8, GEAR_WIDTH)
s3d.chamfer(web, CHAMFER_LEN)
s3d.join(gear, web)
tooth = s3d.box("tooth", TOOTH_HEIGHT, TOOTH_WIDTH, GEAR_WIDTH)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, GEAR_RADIUS))
s3d.join(gear, teeth)