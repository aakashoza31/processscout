import sand3d as s3d
import math

BASE_SIZE = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 30.0
FRAME_WALL_THICKNESS = 4.0
FRAME_HEIGHT = 10.0
SCREW_HOLE_DIAMETER = 4.0
CORNER_HOLE_DIAMETER = 5.0
CORNER_HOLE_OFFSET = 10.0
CHAMFER_DIST = 0.5

hex_radius = FRAME_OUTER_RADIUS / 2
hex_inner_radius = hex_radius - FRAME_WALL_THICKNESS / math.cos(math.pi / 6)
hex_top_radius = hex_inner_radius - CHAMFER_DIST / math.cos(math.pi / 6)
base = s3d.box("Part", BASE_SIZE, BASE_SIZE, BASE_THICKNESS)
frame = s3d.extrude("raised hex", s3d.polygon(6, 2 * hex_inner_radius), FRAME_HEIGHT - CHAMFER_DIST, on=base.face("top"))
bevel = s3d.extrude("frame top bevel", s3d.polygon(6, 2 * hex_top_radius), CHAMFER_DIST, on=frame.face("top"))
s3d.join(base, frame, bevel)
mid_radius = FRAME_OUTER_RADIUS * math.sqrt(3) / 2
s3d.hole(base, SCREW_HOLE_DIAMETER, depth=BASE_THICKNESS + FRAME_HEIGHT, on=s3d.ring(6, mid_radius))
corner_offset = BASE_SIZE / 2 - CORNER_HOLE_OFFSET
s3d.hole(base, CORNER_HOLE_DIAMETER, on=[(corner_offset, corner_offset), (-corner_offset, corner_offset), (corner_offset, -corner_offset), (-corner_offset, -corner_offset)])