import sand3d as s3d

KNOB_HEIGHT = 40.0
BASE_RADIUS = 15.0
TOP_RADIUS = 12.0
MID_RADIUS = 13.5
KNURL_PITCH = 12.0
KNURL_COUNT = 30
CHAMFER_DIST = 0.5
HEX_RADIUS = 1.5
HEX_THICKNESS = 1.0

profile = [(BASE_RADIUS, 0), (BASE_RADIUS, 5), (MID_RADIUS, 12), (MID_RADIUS, 22), (TOP_RADIUS, 30), (TOP_RADIUS, KNOB_HEIGHT), (0, KNOB_HEIGHT), (0, 0)]
body = s3d.revolve("KnobBody", profile)
s3d.chamfer(body, CHAMFER_DIST)
knurl = s3d.extrude("Knurl", s3d.polygon(6, HEX_RADIUS * 2), HEX_THICKNESS)
knurls = s3d.at(knurl, on=s3d.ring(KNURL_COUNT, (BASE_RADIUS + TOP_RADIUS) / 2), z=KNOB_HEIGHT / 2)
s3d.join(body, knurls)