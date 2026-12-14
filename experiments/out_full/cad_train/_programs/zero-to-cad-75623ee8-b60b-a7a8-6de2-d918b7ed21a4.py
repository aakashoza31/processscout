import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 5.0
CHAMFER_DIST = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
RIB_WIDTH = PANEL_WIDTH - 10.0
HOLE_DIAMETER = 7.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
BLIND_HOLE_DEPTH = PANEL_THICKNESS - 1.0

plate = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=PANEL_THICKNESS)
s3d.join(plate, rib)
side_profile = s3d.poly([(-4, -5), s3d.arc(center=(-4, 0), r=1, start=90, end=270), (4, 5), s3d.arc(center=(4, 0), r=1, start=270, end=450)])
cutter = s3d.extrude("Side pocket cutter", side_profile, PANEL_THICKNESS + 1.0, on=s3d.Frame((-PANEL_WIDTH / 2 - 1.0, 0, 0), normal=(1, 0, 0)))
s3d.cut(plate, cutter)
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(z=PANEL_THICKNESS + RIB_HEIGHT))