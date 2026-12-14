import sand3d as s3d

OVERALL_DIAMETER = 80.0
SHELL_THICKNESS = 5.0
KNOB_HEIGHT = 30.0
RIM_BEVEL = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_SPACING_ANGLE = 30.0
BORE_DIAMETER = 20.0

outer_radius = OVERALL_DIAMETER / 2
inner_radius = outer_radius - SHELL_THICKNESS
rib_overlap = 0.001
rib_center_radius = inner_radius - RIB_THICKNESS / 2 + rib_overlap / 2

shell = s3d.revolve("shell", [(inner_radius, 0), (outer_radius, 0), (outer_radius, KNOB_HEIGHT - RIM_BEVEL), (outer_radius - RIM_BEVEL, KNOB_HEIGHT), (inner_radius + RIM_BEVEL, KNOB_HEIGHT), (inner_radius, KNOB_HEIGHT - RIM_BEVEL)])
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS + rib_overlap, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, z=(KNOB_HEIGHT - RIB_HEIGHT) / 2, on=s3d.ring(12, rib_center_radius))
s3d.join(shell, ribs)