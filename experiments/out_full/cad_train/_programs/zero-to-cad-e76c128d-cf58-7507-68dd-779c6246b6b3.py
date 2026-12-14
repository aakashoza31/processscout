import sand3d as s3d
import math
INLET_DIAMETER = 30.0
OUTLET_DIAMETER = 80.0
FUNNEL_HEIGHT = 90.0
WALL_THICKNESS = 3.0
INLET_FILLET_RADIUS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 40.0
inlet_radius = INLET_DIAMETER / 2
outlet_radius = OUTLET_DIAMETER / 2
inner_inlet_radius = (INLET_DIAMETER - 2 * WALL_THICKNESS) / 2
mid_z = FUNNEL_HEIGHT * 0.5
outer_radius_mid = inlet_radius + (outlet_radius - inlet_radius) * (mid_z / FUNNEL_HEIGHT)
slope = (outlet_radius - inlet_radius) / (FUNNEL_HEIGHT - FUNNEL_HEIGHT * 0.1)
normalizer = math.sqrt(1 + slope * slope)
radial_offset = WALL_THICKNESS * normalizer
inner_cone_bottom_z = FUNNEL_HEIGHT * 0.1 + WALL_THICKNESS * slope / normalizer
inner_cone_bottom_r = inlet_radius + slope * (inner_cone_bottom_z - FUNNEL_HEIGHT * 0.1) - radial_offset
inner_top_r = outlet_radius - radial_offset
funnel = s3d.revolve("Funnel", [(0, 0), (inlet_radius - INLET_FILLET_RADIUS, 0), (inlet_radius, INLET_FILLET_RADIUS), (inlet_radius, FUNNEL_HEIGHT * 0.1), (outlet_radius, FUNNEL_HEIGHT), (inner_top_r, FUNNEL_HEIGHT), (inner_cone_bottom_r, inner_cone_bottom_z), (inner_inlet_radius, WALL_THICKNESS), (inner_inlet_radius, 0)], angle=360)
rib = s3d.at(s3d.box("ExternalRib", RIB_THICKNESS, WALL_THICKNESS, RIB_HEIGHT), x=outer_radius_mid, z=mid_z - RIB_HEIGHT / 2)
s3d.join(funnel, rib)