import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 5.0
SPLIT_GAP = 2.0
CHAMFER = 0.8
POCKET_RADIUS = 3.0
POCKET_DEPTH = 1.0

washer = s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(washer, INNER_DIAMETER)
split_length = OUTER_DIAMETER - 4.0
half_gap = SPLIT_GAP / 2.0
half_split_length = split_length / 2.0
split_profile = s3d.poly([
    (-half_gap + CHAMFER, -half_split_length),
    (half_gap - CHAMFER, -half_split_length),
    (half_gap, -half_split_length + CHAMFER),
    (half_gap, half_split_length - CHAMFER),
    (half_gap - CHAMFER, half_split_length),
    (-half_gap + CHAMFER, half_split_length),
    (-half_gap, half_split_length - CHAMFER),
    (-half_gap, -half_split_length + CHAMFER),
])
s3d.cut(washer, s3d.extrude("Split cutter", split_profile, THICKNESS))
s3d.pocket(washer, s3d.circle(POCKET_RADIUS * 2.0), depth=POCKET_DEPTH, on=washer.face("top").move(x=OUTER_DIAMETER / 2.0 - 2.0 - POCKET_RADIUS))