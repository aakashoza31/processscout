import sand3d as s3d

BASE_DIAMETER = 80.0
TOP_DIAMETER = 40.0
CHAMBER_HEIGHT = 80.0
SEGMENT_COUNT = 8
WALL_THICKNESS = 4.0
TWIST_PER_SEGMENT = 12
VENT_RADIUS = 3.0
VENT_DEPTH = 3.5
VENT_COUNT_PER_LEVEL = 12

chamber = s3d.loft("twisted_chamber",
    s3d.at(s3d.circle(BASE_DIAMETER), z=0),
    s3d.at(s3d.circle(75), z=10, rz=12),
    s3d.at(s3d.circle(70), z=20, rz=24),
    s3d.at(s3d.circle(65), z=30, rz=36),
    s3d.at(s3d.circle(60), z=40, rz=48),
    s3d.at(s3d.circle(55), z=50, rz=60),
    s3d.at(s3d.circle(50), z=60, rz=72),
    s3d.at(s3d.circle(45), z=70, rz=84),
    s3d.at(s3d.circle(TOP_DIAMETER), z=CHAMBER_HEIGHT, rz=96))
inner = s3d.loft("chamber_cavity",
    s3d.at(s3d.circle(72), z=0),
    s3d.at(s3d.circle(67), z=10, rz=12),
    s3d.at(s3d.circle(62), z=20, rz=24),
    s3d.at(s3d.circle(57), z=30, rz=36),
    s3d.at(s3d.circle(52), z=40, rz=48),
    s3d.at(s3d.circle(47), z=50, rz=60),
    s3d.at(s3d.circle(42), z=60, rz=72),
    s3d.at(s3d.circle(37), z=70, rz=84),
    s3d.at(s3d.circle(32), z=CHAMBER_HEIGHT, rz=96))
s3d.cut(chamber, inner)
s3d.hole(chamber, VENT_RADIUS * 2, depth=VENT_DEPTH, on=s3d.ring(VENT_COUNT_PER_LEVEL, 30).move(z=26.4))
s3d.hole(chamber, VENT_RADIUS * 2, depth=VENT_DEPTH, on=s3d.ring(VENT_COUNT_PER_LEVEL, 30).move(z=52.8))