import sand3d as s3d
import math
BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
TOP_LENGTH = 60.0
TOP_WIDTH = 30.0
BRACKET_HEIGHT = 80.0
RIB_COUNT = 4
RIB_SPACING = BRACKET_HEIGHT / (RIB_COUNT + 1)
RIB_HEIGHT = 12.0
RIB_DEPTH = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
body = s3d.loft("PowerSteeringBracket", s3d.rect(BASE_LENGTH, BASE_WIDTH), s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=BRACKET_HEIGHT))
s3d.chamfer(body, CHAMFER_SIZE, edges="start", angle=30)
def rib(z):
    return s3d.at(s3d.box("rib", BASE_LENGTH, RIB_DEPTH, RIB_HEIGHT), y=BASE_WIDTH / 2 - RIB_DEPTH / 2, z=z)
s3d.join(body, rib(RIB_SPACING - RIB_HEIGHT / 2), rib(2 * RIB_SPACING - RIB_HEIGHT / 2), rib(3 * RIB_SPACING - RIB_HEIGHT / 2), rib(4 * RIB_SPACING - RIB_HEIGHT / 2))
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_OFFSET, HOLE_OFFSET))