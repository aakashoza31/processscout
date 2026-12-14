import sand3d as s3d

HEAD_DIAMETER = 30.0
HEAD_HEIGHT = 15.0
SHANK_DIAMETER = 10.0
SHANK_LENGTH = 50.0
FILLET_RADIUS = 2.0
KNURL_DEPTH = 0.8
KNURL_WIDTH = 2.0
KNURL_COUNT = 24

shank_radius = SHANK_DIAMETER / 2
head_radius = HEAD_DIAMETER / 2
profile = [
    (0, 0),
    (shank_radius - FILLET_RADIUS, 0),
    s3d.arc(center=(shank_radius - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360),
    (shank_radius, SHANK_LENGTH - FILLET_RADIUS),
    s3d.arc(center=(shank_radius + FILLET_RADIUS, SHANK_LENGTH - FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=90),
    (head_radius - FILLET_RADIUS, SHANK_LENGTH),
    s3d.arc(center=(head_radius - FILLET_RADIUS, SHANK_LENGTH + FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360),
    (head_radius, SHANK_LENGTH + HEAD_HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(head_radius - FILLET_RADIUS, SHANK_LENGTH + HEAD_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (0, SHANK_LENGTH + HEAD_HEIGHT),
]
body = s3d.revolve("KnurledHeadPin", profile)
cutter = s3d.box("knurl cutter", KNURL_DEPTH * 2, KNURL_WIDTH, HEAD_HEIGHT)
cutter = s3d.at(cutter, z=SHANK_LENGTH)
s3d.cut(body, s3d.at(cutter, on=s3d.ring(KNURL_COUNT, head_radius)))