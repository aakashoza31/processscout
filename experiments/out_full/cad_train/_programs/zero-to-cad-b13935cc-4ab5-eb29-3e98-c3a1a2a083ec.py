import sand3d as s3d
import math

OVERALL_DIAMETER = 80
OVERALL_THICKNESS = 15
CENTRAL_SEAT_DIAMETER = 30
CENTRAL_SEAT_DEPTH = 8
SPLIT_GAP_WIDTH = 2
SPLIT_DEPTH_FRACTION = 0.7
KNURL_COUNT = 12
KNURL_WIDTH = 4
KNURL_HEIGHT = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 25
CHAMFER_DISTANCE = 0.5

base = s3d.cylinder("Base", OVERALL_DIAMETER, OVERALL_THICKNESS)
s3d.hole(base, CENTRAL_SEAT_DIAMETER, depth=CENTRAL_SEAT_DEPTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
slot_depth = OVERALL_THICKNESS * SPLIT_DEPTH_FRACTION
slot_height = OVERALL_THICKNESS / 2 + OVERALL_THICKNESS
slot = s3d.box("Split slot", SPLIT_GAP_WIDTH, slot_depth, slot_height)
slot = s3d.at(slot, y=OVERALL_DIAMETER / 2 - SPLIT_GAP_WIDTH / 2, z=-slot_height / 2)
s3d.cut(base, slot)
knurl_height = KNURL_HEIGHT + OVERALL_THICKNESS
knurl = s3d.box("Knurl cutter", KNURL_WIDTH, KNURL_HEIGHT, knurl_height)
knurl = s3d.at(knurl, z=OVERALL_THICKNESS - KNURL_HEIGHT)
s3d.cut(base, s3d.at(knurl, on=s3d.ring(KNURL_COUNT, OVERALL_DIAMETER / 2 - KNURL_WIDTH / 2)))