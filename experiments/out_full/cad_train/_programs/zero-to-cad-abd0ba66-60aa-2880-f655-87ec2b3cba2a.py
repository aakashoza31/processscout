import sand3d as s3d
LENGTH = 80.0
HEIGHT = 20.0
THICKNESS = 10.0
WALL_THICKNESS = 2.0
INLET_DIAM = 15.0
OUTLET_DIAM = 8.0
INLET_DEPTH = 5.0
CHAMFER_DIST = 1.0
TAB_WIDTH = 15.0
TAB_THICKNESS = 5.0
CUTTER_EXTRA = THICKNESS / 10.0
OUTLET_EXTRA = LENGTH / 10.0
body = s3d.extrude("FluidRestrictor", s3d.poly([(-37.5, -10), (41.5, -10), (42.5, -9), (42.5, 9), (41.5, 10), (-37.5, 10)]), THICKNESS)
tab = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_THICKNESS, TAB_WIDTH), THICKNESS), x=-40.0, y=0)
s3d.join(body, tab)
channel_profile = s3d.poly([(-35.5, -8), (40.5, -8), (40.5, 8), s3d.spline([(40.5, 8), (-6.3, 1.6), (9.3, -1.6), (-35.5, -8)])])
channel = s3d.extrude("ChannelCutter", channel_profile, THICKNESS + CUTTER_EXTRA)
s3d.cut(body, channel)
inlet = s3d.at(s3d.cylinder("InletCutter", INLET_DIAM, INLET_DEPTH), x=-38.0, y=0, z=5, ry=90)
s3d.cut(body, inlet)
outlet = s3d.at(s3d.cylinder("OutletCutter", OUTLET_DIAM, LENGTH + TAB_THICKNESS + 2 * OUTLET_EXTRA), x=-37.5, y=0, z=5, ry=90)
s3d.cut(body, outlet)