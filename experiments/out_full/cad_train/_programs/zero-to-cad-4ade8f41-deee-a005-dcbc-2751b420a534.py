import sand3d as s3d
OUTER_DIA = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FLANGE_THICKNESS = 2.0
FLANGE_HEIGHT = 4.0
COUNTERBORE_DIA = 15.0
COUNTERBORE_DEPTH = 8.0
FILLET_RADIUS = 2.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_POSITION = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 30.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 15.0
outer_radius = OUTER_DIA / 2.0
inner_radius = outer_radius - WALL_THICKNESS
cap = s3d.revolve("parametric_cap", [(inner_radius, 0.0), (inner_radius, CAP_HEIGHT), (outer_radius, CAP_HEIGHT), (outer_radius, TAB_HEIGHT), (outer_radius + TAB_THICKNESS, TAB_HEIGHT), (outer_radius + TAB_THICKNESS, 0.0), (outer_radius + FLANGE_THICKNESS, 0.0), (outer_radius + FLANGE_THICKNESS, FLANGE_HEIGHT), (outer_radius, FLANGE_HEIGHT), (outer_radius, 0.0), (inner_radius, 0.0)])
s3d.cut(cap, s3d.at(s3d.cylinder("counterbore_tool", COUNTERBORE_DIA, COUNTERBORE_DEPTH + WALL_THICKNESS), y=CAP_HEIGHT - COUNTERBORE_DEPTH / 2.0, z=CAP_HEIGHT - WALL_THICKNESS / 2.0))