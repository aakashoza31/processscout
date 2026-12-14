import sand3d as s3d

LENGTH = 100.0
HEIGHT = 30.0
THICKNESS = 6.0
CUTOUT_WIDTH = 60.0
CUTOUT_DEPTH = 20.0
CUTOUT_MARGIN_TOP = 5.0
CUTOUT_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
HOLE_EDGE_DISTANCE = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0

cutout_center_y = HEIGHT / 2 - CUTOUT_MARGIN_TOP - CUTOUT_DEPTH / 2
num_ribs = int((LENGTH - RIB_WIDTH) // RIB_SPACING) + 1
rib_y = HEIGHT / 2 - RIB_HEIGHT / 2

rail = s3d.box("WallMountRail", LENGTH, HEIGHT, THICKNESS)
cutter = s3d.box("CutoutTool", CUTOUT_WIDTH, CUTOUT_DEPTH, THICKNESS + 2 * CUTOUT_CHAMFER + 1.0)
s3d.chamfer(cutter, CUTOUT_CHAMFER)
cutter = s3d.at(cutter, y=cutout_center_y, z=-1.0)
s3d.cut(rail, cutter)
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_HEIGHT), THICKNESS), on=s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-6.0, y=rib_y))
s3d.join(rail, ribs)