import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 8.0
WALL_THICKNESS = 2.0
SNAP_RIDGE_WIDTH = 2.0
SNAP_RIDGE_HEIGHT = 3.0
GASKET_GROOVE_DEPTH = 0.8
GASKET_GROOVE_WIDTH = 2.0
HOLE_DIAMETER = 3.0
HOLE_PITCH = 40.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 6.0
TAB_LENGTH = 12.0
TAB_THICKNESS = 2.0
TAB_OFFSET = 8.0

inner_radius = (COVER_DIAMETER - 2 * WALL_THICKNESS) / 2
body = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
cavity = s3d.cylinder("internal cavity", 2 * inner_radius, COVER_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
ridge = s3d.tube("snap ridge", COVER_DIAMETER + SNAP_RIDGE_WIDTH, COVER_DIAMETER - SNAP_RIDGE_WIDTH, SNAP_RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=COVER_THICKNESS - SNAP_RIDGE_HEIGHT)
s3d.join(body, ridge)
groove = s3d.tube("gasket groove cutter", 2 * inner_radius, 2 * (inner_radius - GASKET_GROOVE_WIDTH), GASKET_GROOVE_DEPTH)
groove = s3d.at(groove, z=COVER_THICKNESS - GASKET_GROOVE_DEPTH)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_PITCH, HOLE_PITCH))
tabs = s3d.extrude("mounting tabs", s3d.rect(TAB_LENGTH, TAB_WIDTH, chamfer=CHAMFER_SIZE), TAB_THICKNESS)
tabs = s3d.at(tabs, on=s3d.grid(2, 1, COVER_DIAMETER - 2 * TAB_OFFSET), z=COVER_THICKNESS)
s3d.join(body, tabs)