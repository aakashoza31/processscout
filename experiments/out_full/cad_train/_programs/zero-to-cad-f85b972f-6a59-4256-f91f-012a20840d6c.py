import sand3d as s3d
import math
CHANNEL_LENGTH = 80.0
WEB_HEIGHT = 30.0
FLANGE_WIDTH = 60.0
THICKNESS = 5.0
RIB_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 12.0
EDGE_CLEARANCE = 5.0
CHAMFER_DISTANCE = 0.8

available_length = CHANNEL_LENGTH - 2 * EDGE_CLEARANCE
num_holes = int(available_length // HOLE_SPACING) + 1
actual_spacing = available_length / (num_holes - 1)

section = s3d.poly([(-FLANGE_WIDTH/2, 0), (FLANGE_WIDTH/2, 0), (FLANGE_WIDTH/2, THICKNESS), (THICKNESS/2, THICKNESS), (THICKNESS/2, WEB_HEIGHT/2), (THICKNESS/2 + THICKNESS, WEB_HEIGHT/2), (THICKNESS/2 + THICKNESS, WEB_HEIGHT/2 + RIB_HEIGHT), (THICKNESS/2, WEB_HEIGHT/2 + RIB_HEIGHT), (THICKNESS/2, WEB_HEIGHT + THICKNESS), (FLANGE_WIDTH/2, WEB_HEIGHT + THICKNESS), (FLANGE_WIDTH/2, WEB_HEIGHT + 2*THICKNESS), (-FLANGE_WIDTH/2, WEB_HEIGHT + 2*THICKNESS), (-FLANGE_WIDTH/2, WEB_HEIGHT + THICKNESS), (-THICKNESS/2, WEB_HEIGHT + THICKNESS), (-THICKNESS/2, THICKNESS), (-FLANGE_WIDTH/2, THICKNESS)], chamfer=CHAMFER_DISTANCE)
channel = s3d.extrude("Channel", section, CHANNEL_LENGTH, both=True)
channel = s3d.transform(channel, rx=90)
frames = []
for i in range(num_holes):
    x = (i - (num_holes - 1) / 2) * actual_spacing
    frames.append(s3d.Frame((x, 0, WEB_HEIGHT + 2*THICKNESS), normal=(0, 0, 1)))
    frames.append(s3d.Frame((x, 0, 0), normal=(0, 0, -1)))
s3d.hole(channel, HOLE_DIAMETER, on=frames, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))