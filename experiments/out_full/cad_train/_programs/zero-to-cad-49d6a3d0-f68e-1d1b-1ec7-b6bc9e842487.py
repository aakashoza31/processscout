import sand3d as s3d

KNOB_DIAMETER = 80.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 3.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 6.0
RIB_ANGLE_DEG = 30.0
CENTRAL_HOLE_DIAMETER = 12.0
CHAMFER_SIZE = 0.8

outer_radius = KNOB_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_outer_radius = inner_radius + RIB_HEIGHT
knob = s3d.revolve("SlidingKnob", [(inner_radius, 0), (rib_outer_radius, 0), (rib_outer_radius, RIB_WIDTH), (outer_radius, RIB_WIDTH), (outer_radius, KNOB_HEIGHT), (inner_radius, KNOB_HEIGHT)])
s3d.chamfer(knob, CHAMFER_SIZE, edges="all")