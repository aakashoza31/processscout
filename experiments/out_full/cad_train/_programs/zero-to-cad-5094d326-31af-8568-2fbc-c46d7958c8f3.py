import sand3d as s3d

GEAR_DIA = 80.0
GEAR_THICKNESS = 10.0
HUB_DIA = 30.0
HUB_DEPTH = 4.0
TOOTH_COUNT = 14
TOOTH_HEIGHT = 8.0

gear = s3d.cylinder("Gear", GEAR_DIA, GEAR_THICKNESS)
s3d.pocket(gear, s3d.circle(HUB_DIA), depth=HUB_DEPTH, on=gear.face("bottom"))