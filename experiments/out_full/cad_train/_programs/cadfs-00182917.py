import sand3d as s3d

RADIUS = 0.25
FIRST_X = 37.7
FIRST_Z = 9.97
STRAIGHT_END_X = 711.7
STRAIGHT_END_Z = 9.97
FINAL_X = 792.19
FINAL_Z = -16.15

path = s3d.spline([
    (-FINAL_X / 2, 0, -FINAL_Z),
    (FIRST_X - FINAL_X / 2, 0, FIRST_Z - FINAL_Z),
    (STRAIGHT_END_X - FINAL_X / 2, 0, STRAIGHT_END_Z - FINAL_Z),
    (FINAL_X / 2, 0, 0),
])
s3d.sweep("SweptSolid", s3d.circle(2 * RADIUS), path)