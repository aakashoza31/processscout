import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 100.0
WALL_THICKNESS = 2.0
CHANNEL_DEPTH = 60.0
RIB_HEIGHT = 30.0
RIB_PROTRUSION = 1.5
RIB_SPACING = 12.0
RIB_COUNT = 4
BOLT_HOLE_DIAMETER = 5.0
BOLT_SPACING_WEB = 15.0
BOLT_COUNT_WEB = 3
CHAMFER_SIZE = 0.3

result = s3d.at(s3d.box("web", WALL_THICKNESS, OUTER_HEIGHT, CHANNEL_DEPTH), x=OUTER_WIDTH / 2 - WALL_THICKNESS / 2)
top_flange = s3d.at(s3d.box("top_flange", OUTER_WIDTH, WALL_THICKNESS, CHANNEL_DEPTH), y=OUTER_HEIGHT / 2 - WALL_THICKNESS / 2)
bottom_flange = s3d.at(s3d.box("bottom_flange", OUTER_WIDTH, WALL_THICKNESS, CHANNEL_DEPTH), y=-(OUTER_HEIGHT / 2 - WALL_THICKNESS / 2))
s3d.join(result, top_flange, bottom_flange)
rib = s3d.at(s3d.box("rib", RIB_PROTRUSION, RIB_HEIGHT, RIB_PROTRUSION), x=OUTER_WIDTH / 2 - WALL_THICKNESS - RIB_PROTRUSION / 2)
ribs = s3d.at(rib, on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING))
s3d.join(result, ribs)
web_frames = [s3d.Frame((OUTER_WIDTH / 2 - WALL_THICKNESS / 2, 0, CHANNEL_DEPTH / 2 + z), normal=(1, 0, 0), up=(0, 0, 1)) for z in (-BOLT_SPACING_WEB, 0, BOLT_SPACING_WEB)]
s3d.hole(result, BOLT_HOLE_DIAMETER, on=web_frames)
flange_frames = [s3d.Frame((0, y, CHANNEL_DEPTH / 2), normal=(0, 1, 0), up=(1, 0, 0)) for y in (OUTER_HEIGHT / 2 - WALL_THICKNESS / 2, -(OUTER_HEIGHT / 2 - WALL_THICKNESS / 2))]
s3d.hole(result, BOLT_HOLE_DIAMETER, on=flange_frames)
s3d.chamfer(result, CHAMFER_SIZE, edges="all", angle=30)
