import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 40.0
HEIGHT = 30.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 3.0
KNURL_HEIGHT = 4.0
KNURL_DEPTH = 1.5
NUM_KNURL = 12
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
base_height = HEIGHT - LIP_HEIGHT
lip_outer_radius = inner_radius + LIP_THICKNESS
chamfer_outer_top_radius = lip_outer_radius - CHAMFER_SIZE
chamfer_inner_top_radius = inner_radius + CHAMFER_SIZE
chamfer_start_height = HEIGHT - CHAMFER_SIZE

ring = s3d.revolve("parametric_ring", [
    (outer_radius, 0),
    (outer_radius, base_height),
    (lip_outer_radius, base_height),
    (lip_outer_radius, chamfer_start_height),
    (chamfer_outer_top_radius, HEIGHT),
    (chamfer_inner_top_radius, HEIGHT),
    (inner_radius, chamfer_start_height),
    (inner_radius, 0),
])
cutters = s3d.at(
    s3d.box("knurl_cutter", KNURL_DEPTH, KNURL_HEIGHT, HEIGHT + 2 * KNURL_DEPTH),
    on=s3d.ring(NUM_KNURL, outer_radius - KNURL_DEPTH / 2),
    z=HEIGHT / 2,
)
s3d.cut(ring, cutters)