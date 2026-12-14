import sand3d as s3d
BASE_WIDTH = 60.0
BASE_THICKNESS = 4.0
CURVE_RADIUS = 10.0
DEPTH = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 6.0
profile = s3d.poly([(-30, -7), (30, -7), (30, -3), s3d.arc(center=(20, -3), r=10, start=0, end=90), (-30, 7)])
part = s3d.extrude("Part", profile, DEPTH)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-15, 1, DEPTH), (15, 1, DEPTH)])
s3d.pocket(part, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=part.face("bottom"))