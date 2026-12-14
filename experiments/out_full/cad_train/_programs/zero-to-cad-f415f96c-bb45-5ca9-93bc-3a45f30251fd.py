import sand3d as s3d
import math

BORE_DIAMETER = 40.6
OUTER_DIAMETER = 70.0
COLLAR_LENGTH = 20.0
RELIEF_WIDTH = 8.0
RELIEF_DEPTH = 2.0
PIN_HOLE_DIAMETER = 6.0
KNURL_PITCH = 4.0
KNURL_HEIGHT = 1.0
KNURL_WIDTH = 2.0
CHAMFER_DISTANCE = 0.5
KNURL_OVERLAP = 0.2

knurl_count = int(math.floor(math.pi * OUTER_DIAMETER / KNURL_PITCH))
outer_radius = OUTER_DIAMETER / 2
knurl_center_radius = outer_radius + KNURL_WIDTH / 2 - KNURL_OVERLAP
collar = s3d.tube("collar", OUTER_DIAMETER, BORE_DIAMETER, COLLAR_LENGTH)
s3d.chamfer(collar, CHAMFER_DISTANCE, angle=45)
relief = s3d.at(s3d.box("relief", RELIEF_WIDTH, OUTER_DIAMETER + 2 * CHAMFER_DISTANCE, RELIEF_DEPTH), z=COLLAR_LENGTH / 2 - RELIEF_DEPTH / 2)
s3d.cut(collar, relief)
pin_frame = s3d.Frame((0, 0, COLLAR_LENGTH / 2), normal=(1, 0, 0))
s3d.hole(collar, PIN_HOLE_DIAMETER, on=pin_frame, depth=OUTER_DIAMETER + 2 * CHAMFER_DISTANCE)
knurl = s3d.box("knurl", KNURL_WIDTH, KNURL_HEIGHT, COLLAR_LENGTH)
knurls = s3d.at(knurl, on=s3d.ring(knurl_count, knurl_center_radius))
s3d.join(collar, knurls)