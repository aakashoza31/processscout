import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
WEB_HEIGHT = 40.0
WEB_THICKNESS = 6.0
WEB_DEPTH = 20.0
BRACE_THICKNESS = 5.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_DEPTH = 3.0
HOLE_CLEARANCE = 2.0
CHAMFER_SIZE = 1.0

base = s3d.at(s3d.box("BasePlate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), y=-10)
web = s3d.at(s3d.box("Web", WEB_THICKNESS, WEB_DEPTH, WEB_HEIGHT), y=4, z=10)
s3d.chamfer(web, CHAMFER_SIZE)
front_frames = [s3d.Frame((-WEB_THICKNESS / 4, 14, 30), normal=(0, 1, 0), up=(1, 0, 0)), s3d.Frame((WEB_THICKNESS / 4, 14, 30), normal=(0, 1, 0), up=(1, 0, 0))]
back_frames = [s3d.Frame((-WEB_THICKNESS / 4, -6, 30), normal=(0, -1, 0), up=(1, 0, 0)), s3d.Frame((WEB_THICKNESS / 4, -6, 30), normal=(0, -1, 0), up=(1, 0, 0))]
s3d.hole(web, HOLE_CLEARANCE, on=front_frames, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
s3d.hole(web, HOLE_CLEARANCE, on=back_frames, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
brace_width = PLATE_WIDTH / 2 - BRACE_THICKNESS / 2 - WEB_THICKNESS / 2
brace_x = (PLATE_WIDTH / 2 - BRACE_THICKNESS / 2 + WEB_THICKNESS / 2) / 2
left_brace = s3d.at(s3d.box("LeftBrace", brace_width, BRACE_THICKNESS, PLATE_HEIGHT), x=-brace_x, y=11.5)
right_brace = s3d.at(s3d.box("RightBrace", brace_width, BRACE_THICKNESS, PLATE_HEIGHT), x=brace_x, y=11.5)
s3d.join(base, web, left_brace, right_brace)
