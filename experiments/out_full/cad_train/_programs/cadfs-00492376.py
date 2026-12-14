import sand3d as s3d

OUTER_HALF_WIDTH = 275.0
INNER_HALF_WIDTH = 237.5
PLATE_BOTTOM_Y = -500.0
PLATE_TOP_Y = 500.0
INNER_ARC_RADIUS = 237.5
PLATE_OFFSET = 25.0
PLATE_THICKNESS = 10.0
SUPPORT_HEIGHT = 25.0

plate_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=INNER_ARC_RADIUS, start=180, end=360),
    (INNER_HALF_WIDTH, PLATE_TOP_Y),
    (OUTER_HALF_WIDTH, PLATE_TOP_Y),
    (OUTER_HALF_WIDTH, PLATE_BOTTOM_Y),
    (-OUTER_HALF_WIDTH, PLATE_BOTTOM_Y),
    (-OUTER_HALF_WIDTH, PLATE_TOP_Y),
    (-INNER_HALF_WIDTH, PLATE_TOP_Y),
])
plate = s3d.at(s3d.extrude("plate", plate_profile, PLATE_THICKNESS), z=PLATE_OFFSET)

# These measured points define the lower support strips' two circular boundary arcs.
lower_profile = s3d.poly([
    (-OUTER_HALF_WIDTH, -423.56),
    s3d.arc(through=(-256.49, -435.02), to=(-INNER_HALF_WIDTH, -445.67)),
    (-INNER_HALF_WIDTH, -456.97),
    s3d.arc(through=(-256.48, -446.59), to=(-OUTER_HALF_WIDTH, -435.43)),
])
lower_left = s3d.extrude("lower_left_support", lower_profile, SUPPORT_HEIGHT)
lower_right = s3d.transform(s3d.copy(lower_left), mirror="x")

# These measured points define the upper support strips' two circular boundary arcs.
upper_profile = s3d.poly([
    (-70.89, PLATE_TOP_Y),
    s3d.arc(through=(-177.12, 472.92), to=(-OUTER_HALF_WIDTH, 423.56)),
    (-OUTER_HALF_WIDTH, 435.43),
    s3d.arc(through=(-201.79, 473.82), to=(-123.39, PLATE_TOP_Y)),
])
upper_left = s3d.extrude("upper_left_support", upper_profile, SUPPORT_HEIGHT)
upper_right = s3d.transform(s3d.copy(upper_left), mirror="x")
s3d.join(plate, lower_left, lower_right, upper_left, upper_right)
