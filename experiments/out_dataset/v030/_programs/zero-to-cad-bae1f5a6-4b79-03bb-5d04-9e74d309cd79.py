import sand3d as s3d

COVER_OUTER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
WALL_THICKNESS = 4.0
TAPER_REDUCTION = 8.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_CHAMFER = 0.5
CHAMFER_SIZE = 0.8
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0
BOLT_HOLE_DIAMETER = 4.0

outer_radius = COVER_OUTER_DIAMETER / 2
inner_radius_bottom = outer_radius - WALL_THICKNESS
inner_radius_top = inner_radius_bottom - TAPER_REDUCTION
hole_center_radius = outer_radius - WALL_THICKNESS / 2

cover = s3d.revolve("cover", [(outer_radius, 0), (outer_radius, COVER_HEIGHT), (inner_radius_top, COVER_HEIGHT), (inner_radius_bottom, 0)])
s3d.hole(cover, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, hole_center_radius).move(y=COVER_HEIGHT / 2))
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), y=COVER_HEIGHT / 2, z=COVER_HEIGHT)
s3d.join(cover, tab)
s3d.hole(cover, BOLT_HOLE_DIAMETER, on=s3d.Frame((0, COVER_HEIGHT / 2, COVER_HEIGHT + TAB_THICKNESS)))