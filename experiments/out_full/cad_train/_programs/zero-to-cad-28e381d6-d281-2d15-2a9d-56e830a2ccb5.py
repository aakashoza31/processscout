import sand3d as s3d

GEAR_LENGTH = 80.0
GEAR_WIDTH = 20.0
GEAR_HEIGHT = 15.0
BEVEL_SIZE = 2.0

gear = s3d.box("Gear", GEAR_LENGTH, GEAR_WIDTH, GEAR_HEIGHT)
s3d.chamfer(gear, BEVEL_SIZE, edges="side")
