import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
GEAR_THICKNESS = 8.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 20.0
KEY_WIDTH = 5.0
KEY_DEPTH = 10.0
TOOTH_COUNT = 24
TOOTH_DEPTH = 8.0
PITCH_RADIUS = (OUTER_DIAMETER + INNER_DIAMETER) / 4.0
TOOTH_WIDTH_ANGLE = 360.0 / TOOTH_COUNT
TOOTH_WIDTH = 2 * PITCH_RADIUS * math.tan(math.radians(TOOTH_WIDTH_ANGLE / 2.0)) * 0.8
CHAMFER_DISTANCE = 0.5

gear = s3d.cylinder("Gear", OUTER_DIAMETER, GEAR_THICKNESS)
s3d.hole(gear, INNER_DIAMETER)
s3d.hole(gear, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
key = s3d.box("Key slot cutter", KEY_DEPTH, KEY_WIDTH, GEAR_THICKNESS)
key = s3d.at(key, x=INNER_DIAMETER / 2.0, z=0)
s3d.cut(gear, key)
s3d.chamfer(gear, CHAMFER_DISTANCE, angle=1.0)
tooth = s3d.box("Tooth pocket cutter", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS)
tooth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, OUTER_DIAMETER / 2.0 - TOOTH_DEPTH / 2.0))
s3d.cut(gear, tooth)