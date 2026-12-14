import sand3d as s3d

SHAFT_RADIUS = 2.0
SHAFT_LENGTH = 240.0
SHAFT_START = -25.0
ORNAMENT_START = -25.0
ORNAMENT_LENGTH = 140.0
ORNAMENT_OUTER_RADIUS = 12.46
ORNAMENT_INNER_RADIUS = 8.0
ORNAMENT_SPOKE_WIDTH = 2.0
SPOKE_COUNT = 8
END_ROUND_RADIUS = 1.0

shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
spoke_length = ORNAMENT_OUTER_RADIUS - SHAFT_RADIUS
spoke_center = (ORNAMENT_OUTER_RADIUS + SHAFT_RADIUS) / 2
spokes = s3d.at(s3d.box("radial_web", spoke_length, ORNAMENT_SPOKE_WIDTH, ORNAMENT_LENGTH), on=s3d.ring(SPOKE_COUNT, spoke_center))
pad_radius = ORNAMENT_OUTER_RADIUS - ORNAMENT_INNER_RADIUS
pad_center = ORNAMENT_OUTER_RADIUS - pad_radius / 2
pads = s3d.at(s3d.cylinder("outer_round", pad_radius, ORNAMENT_LENGTH), on=s3d.ring(SPOKE_COUNT, pad_center))
s3d.join(shaft, spokes, pads)