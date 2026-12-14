import sand3d as s3d
import math

BORE_DIAMETER = 10.0
OUTER_DIAMETER = 30.0
COLLAR_LENGTH = 20.0
KNURL_PITCH = 5.0
KNURL_DEPTH = 1.0
KNURL_WIDTH = 1.5
CHAMFER_DISTANCE = 0.8

bore_radius = BORE_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
knurl_count = max(6, int((2 * math.pi * outer_radius) / KNURL_PITCH))
collar = s3d.revolve("Collar", [(bore_radius + CHAMFER_DISTANCE, CHAMFER_DISTANCE), (bore_radius, COLLAR_LENGTH), (outer_radius, COLLAR_LENGTH), (outer_radius, CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, 0), (bore_radius + CHAMFER_DISTANCE, 0)])
cutter_height = COLLAR_LENGTH + 2 * CHAMFER_DISTANCE
cutter = s3d.box("knurl cutter", KNURL_DEPTH, KNURL_WIDTH, cutter_height)
cutter = s3d.at(cutter, z=-CHAMFER_DISTANCE)
s3d.cut(collar, s3d.at(cutter, on=s3d.ring(knurl_count, outer_radius - KNURL_DEPTH / 2)) )