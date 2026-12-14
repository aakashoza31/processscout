import sand3d as s3d
OUTER_RADIUS = 40.0
FRAME_THICKNESS = 5.0
BASE_THICKNESS = 8.0
RAISED_TOP_RADIUS = 20.0
RAISED_TOP_THICKNESS = 6.0
HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.5
HOLE_PATTERN_RADIUS = OUTER_RADIUS - FRAME_THICKNESS / 2
SEGMENTS = 8

outer = s3d.at(s3d.extrude("outer frame", s3d.polygon(SEGMENTS, OUTER_RADIUS), BASE_THICKNESS), rz=22.5)
inner_tool = s3d.at(s3d.extrude("inner opening", s3d.polygon(SEGMENTS, OUTER_RADIUS - FRAME_THICKNESS), BASE_THICKNESS), rz=22.5)
s3d.cut(outer, inner_tool)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
top = s3d.at(s3d.cylinder("raised top", 2 * RAISED_TOP_RADIUS, RAISED_TOP_THICKNESS + CHAMFER_DISTANCE), z=BASE_THICKNESS - CHAMFER_DISTANCE)
s3d.join(outer, top)