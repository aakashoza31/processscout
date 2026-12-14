import sand3d as s3d

LEFT_X = -37.6
STEP_X = 7.0
RIGHT_X = 51.59
LOWER_Z = 0.0
UPPER_Z = 44.45
STEP_Z = 25.21
EXTRUDE_DEPTH = 44.45
TOTAL_DEPTH = 2 * EXTRUDE_DEPTH

profile = s3d.poly([
    (LEFT_X, LOWER_Z),
    (LEFT_X, UPPER_Z),
    (STEP_X, UPPER_Z),
    (STEP_X, STEP_Z),
    (RIGHT_X, STEP_Z),
    (RIGHT_X, LOWER_Z),
])
plane = s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1))
part = s3d.extrude("SteppedExtrusion", profile, TOTAL_DEPTH, both=True, on=plane)
s3d.at(part, x=-(LEFT_X + RIGHT_X) / 2)