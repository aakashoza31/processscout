import sand3d as s3d

CORE_DIAMETER = 30.0
CORE_HEIGHT = 45.0
OUTER_DIAMETER = 60.0
OUTER_HEIGHT = 70.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 10.0
CHAMFER_SIZE = 2.0

core_radius = CORE_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
groove_radius = outer_radius - GROOVE_WIDTH
groove_bottom = OUTER_HEIGHT - GROOVE_DEPTH
outer_chamfer_bottom = OUTER_HEIGHT - CHAMFER_SIZE
outer_top_radius = outer_radius - CHAMFER_SIZE
inner_chamfer_top_radius = groove_radius + CHAMFER_SIZE

spacer = s3d.revolve("spacer", [
    (0, 0),
    (outer_radius, 0),
    (outer_radius, outer_chamfer_bottom),
    (outer_top_radius, OUTER_HEIGHT),
    (inner_chamfer_top_radius, OUTER_HEIGHT),
    (groove_radius, outer_chamfer_bottom),
    (groove_radius, groove_bottom),
    (0, groove_bottom),
])