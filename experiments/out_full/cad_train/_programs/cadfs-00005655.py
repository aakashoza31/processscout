import sand3d as s3d

ORIGIN = 0.0
INNER_X = -431.8
OUTER_X = -660.4
SHOULDER_Y = 463.55
TOP_Y = 615.95
THICKNESS = 3.175

profile = s3d.poly([
    (0, 0),
    (INNER_X, 0),
    (OUTER_X, 0),
    (OUTER_X, SHOULDER_Y),
    (INNER_X, TOP_Y),
    (0, TOP_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)
part = s3d.at(part, x=330.2, y=-307.975)
