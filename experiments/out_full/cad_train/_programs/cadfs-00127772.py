import sand3d as s3d

GEAR_DEPTH = 1.0
ROOT_RADIUS = 9.41
PITCH_RADIUS = 10.45
OUTER_RADIUS = 11.5
BORE_RADIUS = 2.5
TOOTH_COUNT = 20

gear = s3d.gear("ParametricGear", teeth=TOOTH_COUNT, module=1.05, width=GEAR_DEPTH, bore=BORE_RADIUS * 2)