import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
WASHER_THICKNESS = 5.0
CHAMFER_DISTANCE = 2.0
KNURL_HEIGHT = 1.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 0.5
KNURL_COUNT = 24

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
knurl_radius = (outer_radius + inner_radius) / 2
union_overlap = KNURL_HEIGHT / 1000

washer = s3d.revolve("Washer", [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, WASHER_THICKNESS - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, WASHER_THICKNESS),
    (inner_radius + CHAMFER_DISTANCE, WASHER_THICKNESS),
    (inner_radius, WASHER_THICKNESS - CHAMFER_DISTANCE),
])
knurls = s3d.at(
    s3d.box("Knurls", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT + union_overlap),
    on=s3d.ring(KNURL_COUNT, knurl_radius),
    z=WASHER_THICKNESS,
)
s3d.join(washer, knurls)