import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_HOLE_RADIUS = 5.0
SPACER_HEIGHT = 20.0
GROOVE_RADIUS = 8.0
GROOVE_HEIGHT = 4.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
CHAMFER_DISTANCE = 1.0

groove_bottom = SPACER_HEIGHT / 2 - GROOVE_HEIGHT / 2
groove_top = SPACER_HEIGHT / 2 + GROOVE_HEIGHT / 2
top_inner_radius = INNER_HOLE_RADIUS + CHAMFER_DISTANCE
top_outer_radius = OUTER_RADIUS - CHAMFER_DISTANCE
top_chamfer_z = SPACER_HEIGHT - CHAMFER_DISTANCE

spacer = s3d.revolve("spacer", [
    (INNER_HOLE_RADIUS, 0.0),
    (INNER_HOLE_RADIUS, groove_bottom),
    (GROOVE_RADIUS, groove_bottom),
    (GROOVE_RADIUS, groove_top),
    (INNER_HOLE_RADIUS, groove_top),
    (INNER_HOLE_RADIUS, top_chamfer_z),
    (top_inner_radius, SPACER_HEIGHT),
    (top_outer_radius, SPACER_HEIGHT),
    (OUTER_RADIUS, top_chamfer_z),
    (OUTER_RADIUS, 0.0),
])