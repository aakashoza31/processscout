import sand3d as s3d
import math

BOTTOM_WIDTH = 80.0
CHANNEL_LENGTH = 100.0
TOTAL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_Y = 20.0
HOLE_COUNT_Y = int(CHANNEL_LENGTH / HOLE_SPACING_Y) + 1
CHAMFER_DISTANCE = 0.8
DOVETAIL_BASE = 8.0
DOVETAIL_TOP = 3.0
DOVETAIL_DEPTH = 2.5

channel = s3d.box("Channel", BOTTOM_WIDTH, CHANNEL_LENGTH, TOTAL_HEIGHT)
cavity = s3d.box("Cavity", BOTTOM_WIDTH - WALL_THICKNESS, CHANNEL_LENGTH, TOTAL_HEIGHT - WALL_THICKNESS)
s3d.at(cavity, x=WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(channel, cavity)

groove_profile = s3d.poly([(0, -DOVETAIL_BASE / 2), (-DOVETAIL_DEPTH, -DOVETAIL_TOP / 2), (-DOVETAIL_DEPTH, DOVETAIL_TOP / 2), (0, DOVETAIL_BASE / 2)])
groove = s3d.extrude("Dovetail groove cutter", groove_profile, CHANNEL_LENGTH)
s3d.at(groove, x=-BOTTOM_WIDTH / 2 + WALL_THICKNESS, y=0, z=TOTAL_HEIGHT / 2, rx=90)
s3d.cut(channel, groove)

holes = s3d.cylinder("Hole cutters", HOLE_DIAMETER, TOTAL_HEIGHT + WALL_THICKNESS)
s3d.at(holes, x=-BOTTOM_WIDTH / 2 + WALL_THICKNESS / 2, z=-WALL_THICKNESS / 2)
s3d.cut(channel, s3d.at(holes, on=s3d.grid(1, HOLE_COUNT_Y, 0, HOLE_SPACING_Y)))