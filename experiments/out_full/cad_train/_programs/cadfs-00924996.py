import sand3d as s3d

CENTRAL_OUTER_RADIUS = 22.5
CENTRAL_BORE_RADIUS = 16.05
LOBE_RADIUS = 10.0
LOBE_PITCH_RADIUS = 34.0
THICKNESS = 9.0
EDGE_FILLET_RADIUS = 2.0
HEXAGON_RADIUS = 6.4
LOBE_COUNT = 6
CONNECTOR_LENGTH = LOBE_PITCH_RADIUS - (CENTRAL_OUTER_RADIUS - LOBE_RADIUS)
CONNECTOR_CENTER_RADIUS = CENTRAL_OUTER_RADIUS - LOBE_RADIUS + CONNECTOR_LENGTH / 2

body = s3d.cylinder("body", CENTRAL_OUTER_RADIUS * 2, THICKNESS)
lobes = s3d.at(s3d.cylinder("lobe", LOBE_RADIUS * 2, THICKNESS), on=s3d.ring(LOBE_COUNT, LOBE_PITCH_RADIUS))
bridges = s3d.at(s3d.extrude("bridge", s3d.ellipse(CONNECTOR_LENGTH, LOBE_RADIUS * 2), THICKNESS), on=s3d.ring(LOBE_COUNT, CONNECTOR_CENTER_RADIUS))
body = s3d.join(body, lobes, bridges)
s3d.hole(body, CENTRAL_BORE_RADIUS * 2)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="all")
hex_cutter = s3d.extrude("hex cutter", s3d.polygon(6, HEXAGON_RADIUS * 2), THICKNESS * 2, both=True)
s3d.cut(body, s3d.at(hex_cutter, on=s3d.ring(LOBE_COUNT, LOBE_PITCH_RADIUS)))