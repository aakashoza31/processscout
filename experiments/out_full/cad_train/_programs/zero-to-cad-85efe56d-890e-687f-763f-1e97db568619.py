import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
HEX_MARGIN = 5.0
FRAME_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_RADIUS = 25.0
HOLE_ANGLE_STEP = 45.0

HEX_DIAMETER = 2 * (OUTER_RADIUS + HEX_MARGIN)
INNER_HEX_DIAMETER = HEX_DIAMETER - 2 * FRAME_THICKNESS
FRAME_TOP = BASE_THICKNESS + FRAME_HEIGHT

base = s3d.tube("Annular base", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, BASE_THICKNESS)
frame_profile = s3d.polygon(6, HEX_DIAMETER)
inner_frame_profile = s3d.polygon(6, INNER_HEX_DIAMETER)
frame_outer = s3d.extrude("Hexagonal frame outer", frame_profile, FRAME_HEIGHT)
frame_inner = s3d.extrude("Hexagonal frame opening", inner_frame_profile, FRAME_HEIGHT)
frame = s3d.cut(frame_outer, frame_inner)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="top")
s3d.join(base, frame)
