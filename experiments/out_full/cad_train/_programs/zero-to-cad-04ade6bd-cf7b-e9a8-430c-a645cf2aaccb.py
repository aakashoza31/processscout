import sand3d as s3d

TOOTH_COUNT = 46
MODULE = 2.0
GEAR_THICKNESS = 10.0

gear = s3d.gear("gear", TOOTH_COUNT, MODULE, GEAR_THICKNESS)
