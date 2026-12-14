import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_INNER_RADIUS = 26.0
FRAME_OUTER_RADIUS = 30.0
FRAME_HEIGHT = 12.0
FRAME_TOP_FILLET_HEIGHT = 2.0
HEX_FLAT_TO_FLAT = 8.0
HEX_DEPTH = 6.0
HEX_SIDE = HEX_FLAT_TO_FLAT / math.sqrt(3.0)
HEX_COUNT = 4
HEX_RADIUS = (FRAME_INNER_RADIUS + FRAME_OUTER_RADIUS) / 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET_X = 30.0
MOUNT_HOLE_OFFSET_Y = 20.0
FRAME_CHAMFER = 0.5

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
# Radial-height outline; these hundredth-mm coordinates sample the circular crown fillet.
frame_profile_points = [(FRAME_INNER_RADIUS, 0), (FRAME_INNER_RADIUS, FRAME_HEIGHT - FRAME_TOP_FILLET_HEIGHT), (27.17, 10.77), (28, 11.41), (28.83, 11.85), (29.41, 12), (30, 12), (FRAME_OUTER_RADIUS, 0), (FRAME_INNER_RADIUS, 0)]
frame = s3d.revolve("Frame", frame_profile_points)
frame = s3d.at(frame, z=BASE_THICKNESS)
result = s3d.join(base, frame)
hex_tool = s3d.extrude("Hex socket", s3d.polygon(6, HEX_SIDE), BASE_THICKNESS + FRAME_HEIGHT + HEX_DEPTH)
hex_tool = s3d.at(hex_tool, z=-HEX_DEPTH)
hex_frames = s3d.ring(HEX_COUNT, HEX_RADIUS, start=0)
s3d.cut(result, s3d.at(hex_tool, on=hex_frames))
s3d.hole(result, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))