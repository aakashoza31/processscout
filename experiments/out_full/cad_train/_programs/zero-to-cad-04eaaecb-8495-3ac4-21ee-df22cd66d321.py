import sand3d as s3d
TOTAL_HEIGHT = 80
BASE_THICKNESS = 10
RAIL_RADIUS = 15
HOLE_DIAMETER = 5
FILLET_RADIUS = 2
CHAMFER_SIZE = 0.8

bracket = s3d.revolve("Bracket", [(0, 0), (BASE_THICKNESS, 0), (BASE_THICKNESS, TOTAL_HEIGHT - RAIL_RADIUS), s3d.arc(center=(BASE_THICKNESS, TOTAL_HEIGHT), r=RAIL_RADIUS, start=-90, end=90), (0, TOTAL_HEIGHT + RAIL_RADIUS)])
s3d.fillet(bracket, FILLET_RADIUS)
s3d.hole(bracket, HOLE_DIAMETER, depth=BASE_THICKNESS * 2, on=[s3d.Frame((BASE_THICKNESS / 2, 0, TOTAL_HEIGHT * 0.4), normal=(0, -1, 0)), s3d.Frame((BASE_THICKNESS / 2, 0, TOTAL_HEIGHT * 0.7), normal=(0, -1, 0))])
s3d.chamfer(bracket, CHAMFER_SIZE)