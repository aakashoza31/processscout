import sand3d as s3d

OUTER_X = 40
INNER_X = 25
NECK_X = 10
OUTER_Y = 30
SHOULDER_Y = 10
NECK_Y = 15
HOLE_RADIUS = 5
THICKNESS = 10

part = s3d.extrude("Part", s3d.poly([
    (0, NECK_Y),
    (-NECK_X, NECK_Y),
    (-NECK_X, OUTER_Y),
    (-OUTER_X, OUTER_Y),
    (-OUTER_X, SHOULDER_Y),
    (-INNER_X, SHOULDER_Y),
    (-INNER_X, 0),
    (-INNER_X, -SHOULDER_Y),
    (-OUTER_X, -SHOULDER_Y),
    (-OUTER_X, -OUTER_Y),
    (-NECK_X, -OUTER_Y),
    (-NECK_X, -NECK_Y),
    (0, -NECK_Y),
    (NECK_X, -NECK_Y),
    (NECK_X, -OUTER_Y),
    (OUTER_X, -OUTER_Y),
    (OUTER_X, -SHOULDER_Y),
    (INNER_X, -SHOULDER_Y),
    (INNER_X, 0),
    (INNER_X, SHOULDER_Y),
    (OUTER_X, SHOULDER_Y),
    (OUTER_X, OUTER_Y),
    (NECK_X, OUTER_Y),
    (NECK_X, NECK_Y),
]), THICKNESS)
s3d.hole(part, HOLE_RADIUS * 2)