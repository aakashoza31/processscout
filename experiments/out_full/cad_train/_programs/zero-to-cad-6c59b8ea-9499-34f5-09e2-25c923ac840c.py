import sand3d as s3d

TOTAL_LENGTH = 80.0
FRONT_HEX_RADIUS = 30.0
REAR_RADIUS = 20.0
SEGMENT_HEIGHT = 10.0
SCALING_FACTOR = 0.85
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 25.0
HOLE_COUNT = 6
CHAMFER_DISTANCE = 1.0

body = s3d.loft("ReceiverCasing",
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS), on=s3d.Frame((0, 0, 0))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR), on=s3d.Frame((0, 0, SEGMENT_HEIGHT))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 2), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 2))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 3), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 3))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 4), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 4))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 5), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 5))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 6), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 6))),
    s3d.at(s3d.polygon(6, FRONT_HEX_RADIUS * SCALING_FACTOR ** 7), on=s3d.Frame((0, 0, SEGMENT_HEIGHT * 7))),
    s3d.at(s3d.circle(REAR_RADIUS * 2), on=s3d.Frame((0, 0, TOTAL_LENGTH))))
s3d.chamfer(body, CHAMFER_DISTANCE / 4)