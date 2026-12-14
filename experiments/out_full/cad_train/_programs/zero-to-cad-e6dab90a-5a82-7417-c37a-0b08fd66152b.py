import sand3d as s3d
BASE_SIZE = 60.0
TOP_WIDTH = 80.0
TOP_HEIGHT = 40.0
LOFT_HEIGHT = 70.0
CORNER_RADIUS = 4.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
SIDE_HOLE_COUNT = 4
EDGE_MARGIN = 5.0
part = s3d.loft("LoftedPart", s3d.at(s3d.rect(BASE_SIZE, BASE_SIZE), z=0), s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=LOFT_HEIGHT))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="all")
s3d.fillet(part, CORNER_RADIUS, edges="end")
hole_frames = [s3d.Frame((0, -22.5, 35), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -7.5, 35), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 7.5, 35), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 22.5, 35), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)