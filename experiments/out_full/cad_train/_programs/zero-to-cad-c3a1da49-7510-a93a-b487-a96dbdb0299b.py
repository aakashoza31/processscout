import sand3d as s3d

COVER_HEIGHT = 40
OUTER_RADIUS = 30
WALL_THICKNESS = 5
SNAP_RIDGE_HEIGHT = 2
SNAP_RIDGE_WIDTH = 4
GUIDE_WIDTH = 12
GUIDE_DEPTH = 3
GUIDE_HEIGHT = 15
GUIDE_MARGIN = 5
CHAMFER_SIZE = 0.5

inner_radius = OUTER_RADIUS - WALL_THICKNESS
outer_ridge_radius = OUTER_RADIUS + SNAP_RIDGE_WIDTH
ridge_base_height = COVER_HEIGHT - SNAP_RIDGE_HEIGHT
top_chamfer_height = SNAP_RIDGE_HEIGHT - CHAMFER_SIZE
top_rim_radius = outer_ridge_radius - CHAMFER_SIZE
inner_top_radius = OUTER_RADIUS - CHAMFER_SIZE

cover = s3d.revolve("Cover", [
    (inner_radius, 0),
    (inner_radius, ridge_base_height),
    (OUTER_RADIUS, ridge_base_height),
    (OUTER_RADIUS, COVER_HEIGHT),
    (outer_ridge_radius, COVER_HEIGHT),
    (outer_ridge_radius, COVER_HEIGHT + top_chamfer_height),
    (top_rim_radius, COVER_HEIGHT + SNAP_RIDGE_HEIGHT),
    (inner_top_radius, COVER_HEIGHT + SNAP_RIDGE_HEIGHT),
    (OUTER_RADIUS, COVER_HEIGHT + top_chamfer_height),
    (OUTER_RADIUS, 0),
])
guide = s3d.at(
    s3d.box("GuideCutter", GUIDE_WIDTH, GUIDE_DEPTH, GUIDE_HEIGHT),
    x=inner_radius - GUIDE_DEPTH / 2,
    z=COVER_HEIGHT - GUIDE_MARGIN - GUIDE_HEIGHT,
)
s3d.cut(cover, guide)