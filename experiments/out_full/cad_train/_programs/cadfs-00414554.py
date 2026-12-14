import sand3d as s3d

SHAFT_RADIUS = 1.5
SHAFT_LENGTH = 65.5
FIRST_CAP_RADIUS = 2.5
FIRST_CAP_DEPTH = 1.5
SECOND_CAP_RADIUS = 1.75
SECOND_CAP_DEPTH = 1.5
CAP_CHAMFER = 1.5

shaft = s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
first_cap = s3d.extrude("FirstCap", s3d.circle(2 * FIRST_CAP_RADIUS), FIRST_CAP_DEPTH, on=s3d.Frame((0, 0, SHAFT_LENGTH)))
second_cap = s3d.extrude("SecondCap", s3d.circle(2 * SECOND_CAP_RADIUS), SECOND_CAP_DEPTH, on=s3d.Frame((0, 0, SHAFT_LENGTH + FIRST_CAP_DEPTH)))
s3d.chamfer(second_cap, CAP_CHAMFER, edges="top", angle=30)
s3d.join(shaft, first_cap, second_cap)