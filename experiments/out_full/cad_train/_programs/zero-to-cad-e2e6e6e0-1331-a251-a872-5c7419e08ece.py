import sand3d as s3d

TOTAL_HEIGHT = 20.0
HEAD_HEIGHT = 8.0
HEAD_FLAT_DISTANCE = 12.0
SHANK_LENGTH = 12.0
SHANK_OUTER_DIAMETER = 6.0
CENTRAL_HOLE_DIAMETER = 4.0
KNURL_RIB_HEIGHT = 1.0
KNURL_RIB_WIDTH = 0.5
KNURL_RIB_COUNT = 12
CHAMFER_DISTANCE = 0.5

head = s3d.extrude("head", s3d.polygon(6, 2 * HEAD_FLAT_DISTANCE), HEAD_HEIGHT)
s3d.chamfer(head, CHAMFER_DISTANCE)
shank = s3d.cylinder("shank", SHANK_OUTER_DIAMETER, SHANK_LENGTH)
s3d.join(head, shank)
s3d.hole(head, CENTRAL_HOLE_DIAMETER)
ribs = s3d.at(
    s3d.box("knurl rib", KNURL_RIB_WIDTH, KNURL_RIB_HEIGHT, SHANK_LENGTH),
    on=s3d.ring(KNURL_RIB_COUNT, SHANK_OUTER_DIAMETER / 2 + KNURL_RIB_WIDTH / 2, start=90),
    rz=-90,
)
s3d.join(head, ribs)