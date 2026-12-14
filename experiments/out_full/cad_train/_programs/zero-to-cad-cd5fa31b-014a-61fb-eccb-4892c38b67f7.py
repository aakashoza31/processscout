import sand3d as s3d
import math

SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 40.0
HEAD_BASE_DIAMETER = 45.0
HEAD_TOP_DIAMETER = 20.0
HEAD_HEIGHT = 25.0
CENTRAL_HOLE_DIAMETER = 10.0
CHAMFER_SIZE = 1.0
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 6.0
KNURL_DEPTH = 1.5
KNURL_CIRCUMFERENTIAL_COUNT = 12
KNURL_AXIAL_REPEAT = 4
KNURL_AXIAL_SPACING = 8.0

shaft_radius = SHAFT_DIAMETER / 2
head_base_radius = HEAD_BASE_DIAMETER / 2
head_top_radius = HEAD_TOP_DIAMETER / 2
chamfer_slope = (head_base_radius - head_top_radius) / HEAD_HEIGHT
chamfer_radial = CHAMFER_SIZE / math.sqrt(1 + chamfer_slope ** 2)
chamfer_vertical = CHAMFER_SIZE * chamfer_slope / math.sqrt(1 + chamfer_slope ** 2)
body = s3d.revolve("Turned body", [(0, 0), (shaft_radius, 0), (shaft_radius, SHAFT_LENGTH), (head_base_radius, SHAFT_LENGTH), (head_top_radius + chamfer_radial, SHAFT_LENGTH + HEAD_HEIGHT - chamfer_vertical), (head_top_radius, SHAFT_LENGTH + HEAD_HEIGHT)])
tool = s3d.extrude("Knurl cutter", s3d.rect(KNURL_WIDTH, KNURL_HEIGHT), KNURL_DEPTH + 2.0, both=True)
body = s3d.cut(body, s3d.at(s3d.copy(tool), on=s3d.ring(KNURL_CIRCUMFERENTIAL_COUNT, shaft_radius - KNURL_DEPTH / 2).move(z=-SHAFT_LENGTH / 2 + 3 * KNURL_AXIAL_SPACING + KNURL_DEPTH / 2)))
body = s3d.cut(body, s3d.at(tool, on=s3d.ring(KNURL_CIRCUMFERENTIAL_COUNT, shaft_radius - KNURL_DEPTH / 2).move(z=-SHAFT_LENGTH / 2 + 4 * KNURL_AXIAL_SPACING + KNURL_DEPTH / 2)))