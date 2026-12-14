import sand3d as s3d

OVERALL_DIAMETER = 40.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
SIDE_CURVE_HEIGHT = 10.0
CURVE_RADIUS = 5.0
PILOT_HOLE_DIAMETER = 4.0
TOP_FILLET_RADIUS = 2.0
BOTTOM_CHAMFER = 0.5
RIB_THICKNESS = 1.5
RIB_HEIGHT = 12.0
RIB_WIDTH = 6.0

outer_radius = OVERALL_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_inner_radius = inner_radius - RIB_THICKNESS
rib_clearance = WALL_THICKNESS / 2
rib_cutter_outer_radius = inner_radius + rib_clearance
rib_center_height = HEIGHT / 2
rib_bottom = rib_center_height - RIB_HEIGHT / 2
rib_depth = rib_cutter_outer_radius - rib_inner_radius

knob = s3d.revolve("knob", [
    (inner_radius, 0),
    (outer_radius - BOTTOM_CHAMFER, 0),
    (outer_radius, BOTTOM_CHAMFER),
    (outer_radius, HEIGHT - SIDE_CURVE_HEIGHT),
    s3d.arc(center=(21.5, 25.5), r=5.7, start=-105.255, end=127.875),
    (inner_radius, HEIGHT),
    (inner_radius, 0),
])
rib_pocket = s3d.at(s3d.box("rib_cutter", rib_depth, RIB_WIDTH, RIB_HEIGHT), x=rib_inner_radius + rib_depth / 2, y=0, z=rib_bottom)
s3d.cut(knob, rib_pocket)