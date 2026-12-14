import sand3d as s3d

BASE_LENGTH = 80.0
BASE_THICKNESS = 10.0
WEB_HEIGHT = 60.0
WEB_THICKNESS_TOP = 6.0
HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 2.0

bracket = s3d.revolve("Bracket", [(0, 0), (BASE_LENGTH, 0), (BASE_LENGTH, BASE_THICKNESS), (BASE_THICKNESS, BASE_THICKNESS), (WEB_THICKNESS_TOP, WEB_HEIGHT), (0, WEB_HEIGHT)], angle=90)
s3d.chamfer(bracket, CHAMFER_DISTANCE, angle=30)
s3d.transform(bracket, x=-BASE_LENGTH / 2, y=-BASE_LENGTH / 2)
end_face = s3d.Frame((-BASE_LENGTH / 2, 0, 0), normal=(1, 0, 0))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(3, 1, BASE_LENGTH / 4, on=end_face))