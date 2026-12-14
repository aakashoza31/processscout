import sand3d as s3d

CAP_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 4
DOME_BULGE = 10

outer_radius = CAP_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mid_outer_radius = outer_radius + DOME_BULGE
mid_inner_radius = inner_radius + DOME_BULGE
profile = s3d.spline([(outer_radius, 0), (mid_outer_radius, CAP_HEIGHT / 2), (outer_radius, CAP_HEIGHT), (inner_radius, CAP_HEIGHT), (mid_inner_radius, CAP_HEIGHT / 2), (inner_radius, 0)], closed=True)
cap = s3d.revolve("CapShell", profile)