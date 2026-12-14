import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
LENGTH = 60.0
SPLIT_GAP = 1.0
KEY_WIDTH = 5.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 4

WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
KEY_DEPTH = WALL_THICKNESS * 0.6
SPLIT_DEPTH = WALL_THICKNESS * 0.8
HOLE_CIRCLE_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2
CUTTER_DEPTH = LENGTH + 2
HOLE_PLANE_Z = LENGTH * 0.1

body = s3d.cylinder("body", 2 * OUTER_RADIUS, LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
s3d.hole(body, 2 * INNER_RADIUS)
key_cutter = s3d.box("key cutter", KEY_WIDTH, KEY_DEPTH, LENGTH)
key_cutter = s3d.at(key_cutter, x=OUTER_RADIUS - KEY_DEPTH / 2)
s3d.cut(body, key_cutter)
split_cutter = s3d.box("split cutter", SPLIT_DEPTH, SPLIT_GAP, LENGTH)
split_cutter = s3d.at(split_cutter, x=OUTER_RADIUS - SPLIT_DEPTH / 2)
s3d.cut(body, split_cutter)
hole_tools = s3d.at(s3d.cylinder("mount hole cutter", MOUNT_HOLE_DIA, CUTTER_DEPTH), on=s3d.ring(MOUNT_HOLE_COUNT, HOLE_CIRCLE_RADIUS), z=HOLE_PLANE_Z - CUTTER_DEPTH)
s3d.cut(body, hole_tools)