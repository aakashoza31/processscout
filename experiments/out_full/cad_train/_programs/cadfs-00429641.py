import sand3d as s3d

EXTRUSION_DEPTH = 4.572
HOLE_RADIUS = 2.68
# Sketch points and tangent vectors are translated sketch data, rounded to 0.01 mm.
A = (8.62, -1.27)
B = (-1.54, 5.44)
C = (-2.23, 4.40)
D = (-5.17, 6.23)
P = (-8.63, 0.98)
F = (2.04, -6.06)
G = (5.84, -5.49)
HOLE_CENTER = (3.42, -2.26)
E4_START_DERIVATIVE = (0.67, -5.50)
E4_END_DERIVATIVE = (3.03, 1.74)
E6_START_DERIVATIVE = (2.85, -1.15)
E6_END_DERIVATIVE = (4.08, 2.47)

plate = s3d.extrude("ParametricPlate", s3d.poly([A, B, C, s3d.spline([C, D], tangents=((-E4_END_DERIVATIVE[0], -E4_END_DERIVATIVE[1]), (-E4_START_DERIVATIVE[0], -E4_START_DERIVATIVE[1]))), P, F, s3d.spline([F, G], tangents=(E6_START_DERIVATIVE, E6_END_DERIVATIVE))]), EXTRUSION_DEPTH)
s3d.hole(plate, HOLE_RADIUS * 2, on=HOLE_CENTER)