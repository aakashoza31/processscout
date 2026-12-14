import sand3d as s3d

NUMBER_TEETH = 44
MODULE = 2.0
PRESSURE_ANGLE_DEG = 20.0
GEAR_THICKNESS = 10.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 8.0
KNURL_COUNT = 20
KNURL_DEPTH = 2.0
KNURL_WIDTH = 4.0

gear = s3d.cylinder("gear", MODULE * NUMBER_TEETH + 2 * MODULE, GEAR_THICKNESS)
tooth_cutter = s3d.box("tooth_cutter", 2.5, GEAR_THICKNESS, GEAR_THICKNESS)
cutters = s3d.at(tooth_cutter, z=-GEAR_THICKNESS / 2, on=s3d.ring(NUMBER_TEETH, 43.041, start=-6.67))
s3d.cut(gear, cutters)