import sand3d as s3d

CORE_DIAM = 20.0
CORE_LENGTH = 40.0
KNURL_DIAM = 30.0
KNURL_HEIGHT = 15.0
KNURL_PITCH = 2.0
KNURL_DEPTH = 0.8
CHAMFER_SIZE = 0.5
BOOLEAN_OVERLAP = CHAMFER_SIZE / 10
KNURL_RADIUS = KNURL_DIAM / 2 - KNURL_DEPTH / 2
HEAD_TOP = CORE_LENGTH + KNURL_HEIGHT

part = s3d.cylinder("core", CORE_DIAM, CORE_LENGTH)
head = s3d.at(s3d.cylinder("head", KNURL_DIAM, KNURL_HEIGHT), z=CORE_LENGTH)
s3d.chamfer(head, CHAMFER_SIZE, edges="top")
s3d.join(part, head)
tooth = s3d.box("knurl tooth", KNURL_PITCH, KNURL_DEPTH, KNURL_DEPTH + BOOLEAN_OVERLAP)
teeth = s3d.at(tooth, z=HEAD_TOP - BOOLEAN_OVERLAP / 2, on=s3d.ring(24, KNURL_RADIUS))
s3d.join(part, teeth)