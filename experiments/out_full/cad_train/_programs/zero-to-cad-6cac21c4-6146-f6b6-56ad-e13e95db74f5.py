import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 20.0
WASHER_THICKNESS = 5.0
KNURL_DEPTH = 1.0
KNURL_HEIGHT = 1.0
KNURL_COUNT = 12
CHAMFER_SIZE = 0.5

washer = s3d.cylinder("Washer", OUTER_DIAMETER, WASHER_THICKNESS)
s3d.hole(washer, INNER_DIAMETER)
tooth = s3d.box("Tooth", (2 * math.pi * (OUTER_DIAMETER / 2.0)) / KNURL_COUNT * 1.2, KNURL_DEPTH, KNURL_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2.0 + KNURL_DEPTH / 2.0), z=WASHER_THICKNESS)
s3d.join(washer, teeth)
s3d.chamfer(washer, CHAMFER_SIZE, edges="top")