import sand3d as s3d
THICKNESS = 3.0
WEB_RADIUS = 14.3
ARM_ROOT_X = 11.75
ARM_ROOT_Y = 8.14
ARM_TIP_X = 19.2
ARM_TIP_Y = 4.49
UPPER_TIP_X = 4.83
UPPER_TIP_Y = 34.28
CAP_RADIUS = 4.8
HOLE_RADIUS = 10.9
SMALL_RADIUS = 2.0
HOLE_SPACING = 8.0
END_Y = 38.0
END_X = 22.0
plate = s3d.extrude("Plate", s3d.circle(WEB_RADIUS * 2), THICKNESS)
upper = s3d.extrude("arm", s3d.poly([(-ARM_ROOT_X, ARM_ROOT_Y), (-UPPER_TIP_X, UPPER_TIP_Y), (UPPER_TIP_X, UPPER_TIP_Y), (ARM_ROOT_X, ARM_ROOT_Y)]), THICKNESS)
lower = s3d.transform(s3d.copy(upper), mirror="y")
right = s3d.extrude("arm", s3d.poly([(ARM_ROOT_X, ARM_ROOT_Y), (ARM_TIP_X, ARM_TIP_Y), (ARM_TIP_X, -ARM_TIP_Y), (ARM_ROOT_X, -ARM_ROOT_Y)]), THICKNESS)
left = s3d.transform(s3d.copy(right), mirror="x")
caps = s3d.at(s3d.extrude("cap", s3d.circle(CAP_RADIUS * 2), THICKNESS), on=[s3d.Frame((0, END_Y-CAP_RADIUS, 0)), s3d.Frame((0, -END_Y+CAP_RADIUS, 0)), s3d.Frame((END_X-CAP_RADIUS, 0, 0)), s3d.Frame((-END_X+CAP_RADIUS, 0, 0))])
s3d.join(plate, upper, lower, right, left, caps)
s3d.hole(plate, HOLE_RADIUS * 2)
s3d.hole(plate, SMALL_RADIUS * 2, on=s3d.grid(1, 6, 0, HOLE_SPACING).move(y=25))
s3d.hole(plate, SMALL_RADIUS * 2, on=[s3d.Frame((17, 0, 0)), s3d.Frame((-17, 0, 0))])