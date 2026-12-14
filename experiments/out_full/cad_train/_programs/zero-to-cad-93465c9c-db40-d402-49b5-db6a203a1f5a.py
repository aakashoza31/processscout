import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 50.0
FLANGE_THICKNESS = 5.0
BEVEL_SIZE = 2.0
CHAMFER_SIZE = 1.0
WEB_THICKNESS = 6.0
WEB_HEIGHT = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0

web_length = FLANGE_LENGTH - 2 * BEVEL_SIZE
rib_offset = WEB_THICKNESS / 2 + RIB_SPACING / 2 + RIB_WIDTH / 2
base = s3d.box("result", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS)
s3d.chamfer(base, BEVEL_SIZE)
web = s3d.at(s3d.box("web", web_length, WEB_THICKNESS, WEB_HEIGHT), z=FLANGE_THICKNESS)
ribs = s3d.at(s3d.box("ribs", web_length, RIB_WIDTH, RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, y=rib_offset)
rib_other = s3d.at(s3d.copy(ribs), y=-rib_offset)
s3d.join(base, web, ribs, rib_other)
pocket = s3d.at(s3d.box("pocket", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + POCKET_DEPTH), z=FLANGE_THICKNESS + WEB_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, depth=FLANGE_THICKNESS + WEB_HEIGHT + RIB_HEIGHT + 2 * BEVEL_SIZE + FLANGE_THICKNESS, on=(0, 0))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")