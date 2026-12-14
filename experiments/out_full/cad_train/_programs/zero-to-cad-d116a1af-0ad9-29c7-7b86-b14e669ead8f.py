import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
HOUSING_THICKNESS = 15.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
VENT_HOLE_DIAMETER = 2.0
VENT_HOLE_COUNT = 12
MOUNT_HOLE_DIAMETER = 3.0
TAB_THICKNESS = 6.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
mid_wall_radius = (inner_radius + outer_radius) / 2
tab_center_offset = outer_radius + TAB_THICKNESS / 2 - 1
groove_radius = outer_radius - GROOVE_WIDTH / 2

body = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_THICKNESS)
s3d.hole(body, INNER_DIAMETER)
groove = s3d.cylinder("groove cutter", groove_radius * 2, GROOVE_DEPTH)
groove = s3d.at(groove, z=HOUSING_THICKNESS - GROOVE_DEPTH)
s3d.cut(body, groove)
tab = s3d.cylinder("tab", TAB_THICKNESS, HOUSING_THICKNESS)
tab = s3d.at(tab, x=tab_center_offset)
s3d.join(body, tab)
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, mid_wall_radius))
mount_radius = outer_radius * 0.7
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=[(mount_radius, 0), (0, mount_radius), (-mount_radius, 0), (0, -mount_radius)])