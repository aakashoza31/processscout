import sand3d as s3d
HALF_WIDTH = 1.905
TOP_Y = 10.0
SIDE_TOP_X = 0.979
ARC_RADIUS = 0.889
THICKNESS = 0.635
HOLE_RADIUS = 0.635
part = s3d.extrude("ParametricPart", s3d.poly([(-HALF_WIDTH, 0), (HALF_WIDTH, 0), (SIDE_TOP_X, 9.12), s3d.arc(center=(ARC_RADIUS, TOP_Y), r=ARC_RADIUS, start=-84.55, end=-180), s3d.arc(center=(-ARC_RADIUS, TOP_Y), r=ARC_RADIUS, start=0, end=-95.45)]), THICKNESS)
s3d.hole(part, 2 * HOLE_RADIUS, on=(0, 0))