import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
OCTAGON_OUTER_RADIUS = 30.0
FRAME_WALL_THICKNESS = 2.0
FRAME_HEIGHT = 8.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.5
HOLE_CIRCLE_RADIUS = 20.0
HOLE_COUNT = 8
POLYGON_SIDES = 8
POLYGON_ROTATION = 22.5

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
outer_frame = s3d.extrude("outer frame", s3d.polygon(POLYGON_SIDES, 2 * OCTAGON_OUTER_RADIUS), FRAME_HEIGHT)
outer_frame = s3d.chamfer(outer_frame, CHAMFER_DISTANCE, edges="side")
outer_frame = s3d.at(outer_frame, z=BASE_THICKNESS, rz=POLYGON_ROTATION)
inner_cutter = s3d.extrude("inner cutter", s3d.polygon(POLYGON_SIDES, 2 * (OCTAGON_OUTER_RADIUS - FRAME_WALL_THICKNESS)), BASE_THICKNESS + FRAME_HEIGHT)
inner_cutter = s3d.chamfer(inner_cutter, CHAMFER_DISTANCE, edges="side")
inner_cutter = s3d.at(inner_cutter, z=BASE_THICKNESS, rz=POLYGON_ROTATION)
s3d.join(base, outer_frame)
s3d.cut(base, inner_cutter)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))