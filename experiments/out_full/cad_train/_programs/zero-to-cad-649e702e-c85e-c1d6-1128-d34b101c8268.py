import sand3d as s3d
import math
BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 20.0
FRAME_HEIGHT = 6.0
CENTRAL_DISC_RADIUS = 5.0
POCKET_RADIUS = 10.0
POCKET_DEPTH = 4.0
SCREW_HOLE_DIAMETER = 5.0
SCREW_COUNTER_SINK_DIAMETER = 8.5
SCREW_COUNTER_SINK_DEPTH = 2.0
SCREW_PATTERN_RADIUS = 25.0
CHAMFER_SIZE = 0.5
COUNTERSINK_ANGLE = math.degrees(2 * math.atan((SCREW_COUNTER_SINK_DIAMETER - SCREW_HOLE_DIAMETER) / (2 * SCREW_COUNTER_SINK_DEPTH)))
base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
base = s3d.at(base, z=22)
frame = s3d.cylinder("Frame", 2 * FRAME_OUTER_RADIUS, FRAME_HEIGHT)
s3d.hole(frame, 2 * FRAME_INNER_RADIUS)
frame = s3d.at(frame, x=0, y=0, z=BASE_THICKNESS + 22, rx=-90)
s3d.chamfer(frame, CHAMFER_SIZE, edges="all")
boss = s3d.cylinder("Central disc", 2 * CENTRAL_DISC_RADIUS, FRAME_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS + 22)
pocket = s3d.cylinder("Pocket tool", 2 * POCKET_RADIUS, POCKET_DEPTH)
pocket = s3d.at(pocket, z=BASE_THICKNESS + FRAME_HEIGHT + 22 - POCKET_DEPTH)
s3d.cut(boss, pocket)
s3d.join(frame, boss)
s3d.hole(frame, SCREW_HOLE_DIAMETER, csk=(SCREW_COUNTER_SINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.ring(8, SCREW_PATTERN_RADIUS, on=s3d.Frame((0, FRAME_HEIGHT, BASE_THICKNESS + 22), normal=(0, 1, 0), up=(0, 0, 1))))
s3d.join(base, frame)
