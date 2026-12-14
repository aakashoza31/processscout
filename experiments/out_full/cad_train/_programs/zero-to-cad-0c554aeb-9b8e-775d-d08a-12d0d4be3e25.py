import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 70.0
BRACKET_THICKNESS = 10.0
EXTRUSION_HEIGHT = 10.0
CHAMFER_DISTANCE = 1.0
CLEARANCE_HOLE_DIAMETER = 4.0
EDGE_MARGIN = 5.0
HOLE_COUNT = 4

bracket = s3d.extrude("L_bracket", s3d.poly([(-35, -35), (35, -35), (35, -25), (-25, -25), (-25, 35), (-35, 35)], chamfer=CHAMFER_DISTANCE), EXTRUSION_HEIGHT)
vertical_frames = [s3d.Frame((-30, -30, 0), normal=(1, 0, 0)), s3d.Frame((-30, -10, 0), normal=(1, 0, 0)), s3d.Frame((-30, 10, 0), normal=(1, 0, 0)), s3d.Frame((-30, 30, 0), normal=(1, 0, 0))]
s3d.hole(bracket, CLEARANCE_HOLE_DIAMETER, depth=BRACKET_THICKNESS, on=vertical_frames)
horizontal_frame = s3d.Frame((-30, -30, 0), normal=(0, 1, 0))
s3d.hole(bracket, CLEARANCE_HOLE_DIAMETER, depth=BRACKET_THICKNESS, on=horizontal_frame)