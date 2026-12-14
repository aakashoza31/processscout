import sand3d as s3d
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
BODY_LENGTH = 25.0
RIM_HEIGHT = 8.0
RIM_BEVEL = 1.5
PIN_HOLE_DIAMETER = 5.0
PIN_HOLE_OFFSET_FROM_EDGE = 1.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
pin_offset = outer_radius - PIN_HOLE_DIAMETER / 2 - PIN_HOLE_OFFSET_FROM_EDGE
flange = s3d.revolve("Part", [(0, 0), (inner_radius, 0), (inner_radius, BODY_LENGTH), (outer_radius, BODY_LENGTH), (outer_radius, BODY_LENGTH + RIM_HEIGHT - RIM_BEVEL), (outer_radius - RIM_BEVEL, BODY_LENGTH + RIM_HEIGHT), (0, BODY_LENGTH + RIM_HEIGHT)])
s3d.hole(flange, PIN_HOLE_DIAMETER, depth=2 * RIM_HEIGHT, on=(pin_offset, 0))