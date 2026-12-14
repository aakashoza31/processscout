import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
OUTER_MAJOR = 70.0
OUTER_MINOR = 50.0
INNER_MAJOR = 60.0
INNER_MINOR = 40.0
FRAME_HEIGHT = 15.0
OVERLAP_DEPTH = 2.0
CHAMFER_SIZE = 1.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_COUNT = 5

base = s3d.box("base_plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE)
outer = s3d.extrude("elliptical_frame_outer", s3d.ellipse(OUTER_MAJOR, OUTER_MINOR), FRAME_HEIGHT)
inner = s3d.extrude("elliptical_frame_inner_tool", s3d.ellipse(INNER_MAJOR, INNER_MINOR), FRAME_HEIGHT)
frame = s3d.cut(outer, inner)
frame = s3d.at(frame, z=BASE_THICKNESS - OVERLAP_DEPTH)
s3d.join(base, frame)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.ring(SCREW_COUNT, (OUTER_MAJOR / 2 + INNER_MAJOR / 2) / 2))