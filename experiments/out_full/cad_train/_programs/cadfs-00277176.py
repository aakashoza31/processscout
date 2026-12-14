import sand3d as s3d

HALF_NECK_WIDTH = 6.5
NECK_X = 28.5
SHOULDER_X = 57.5
END_X = 82.5
HALF_END_WIDTH = 9.5
EXTRUSION_DEPTH = 7.0
ARC_MID_X = 43.08
ARC_MID_Y = 7.25

profile = s3d.poly([
    (-END_X, -HALF_END_WIDTH),
    (-END_X, 0),
    (-END_X, HALF_END_WIDTH),
    (-SHOULDER_X, HALF_END_WIDTH),
    s3d.spline([(-SHOULDER_X, HALF_END_WIDTH), (-ARC_MID_X, ARC_MID_Y), (-NECK_X, HALF_NECK_WIDTH)]),
    (0, HALF_NECK_WIDTH),
    (NECK_X, HALF_NECK_WIDTH),
    s3d.spline([(NECK_X, HALF_NECK_WIDTH), (ARC_MID_X, ARC_MID_Y), (SHOULDER_X, HALF_END_WIDTH)]),
    (END_X, HALF_END_WIDTH),
    (END_X, 0),
    (END_X, -HALF_END_WIDTH),
    (SHOULDER_X, -HALF_END_WIDTH),
    s3d.spline([(SHOULDER_X, -HALF_END_WIDTH), (ARC_MID_X, -ARC_MID_Y), (NECK_X, -HALF_NECK_WIDTH)]),
    (0, -HALF_NECK_WIDTH),
    (-NECK_X, -HALF_NECK_WIDTH),
    s3d.spline([(-NECK_X, -HALF_NECK_WIDTH), (-ARC_MID_X, -ARC_MID_Y), (-SHOULDER_X, -HALF_END_WIDTH)]),
])
solid = s3d.extrude("ParametricSolid", profile, EXTRUSION_DEPTH, both=True)
solid = s3d.at(solid, z=EXTRUSION_DEPTH / 2)