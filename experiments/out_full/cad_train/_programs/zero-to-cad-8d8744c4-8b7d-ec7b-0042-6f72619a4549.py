import sand3d as s3d

KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 3.0
RECESS_RADIUS = 12.0
RECESS_FLAT_WIDTH = 10.0
RECESS_DEPTH = 2.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 25.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 20.0

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
rib = s3d.at(s3d.box("Top rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), z=KNOB_HEIGHT)
s3d.join(body, rib)
recess_profile = s3d.union if False else None
rect = s3d.box("Recess rectangle", RECESS_DEPTH + 2 * CHAMFER_SIZE * 2, RECESS_FLAT_WIDTH, 2 * RECESS_RADIUS)
rect = s3d.at(rect, x=KNOB_DIAMETER / 2 - RECESS_DEPTH / 2, y=0, z=KNOB_HEIGHT / 2 - RECESS_RADIUS)
round_tool = s3d.cylinder("Recess semicircle", 2 * RECESS_RADIUS, RECESS_DEPTH + 2 * CHAMFER_SIZE * 2)
round_tool = s3d.at(round_tool, x=KNOB_DIAMETER / 2 - RECESS_DEPTH / 2, y=RECESS_FLAT_WIDTH / 2, z=KNOB_HEIGHT / 2 - RECESS_DEPTH / 2, ry=90)
s3d.join(rect, round_tool)
s3d.cut(body, rect)
tab = s3d.box("Sliding tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=-KNOB_DIAMETER / 2 - TAB_THICKNESS / 2, y=0, z=(KNOB_HEIGHT - TAB_HEIGHT) / 2)
s3d.join(body, tab)