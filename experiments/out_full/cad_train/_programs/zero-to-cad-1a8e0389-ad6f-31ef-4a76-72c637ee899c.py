import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
THICKNESS = 5.0
HOLE_OFFSET = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 30.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 0.5

panel = s3d.at(s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, THICKNESS), z=RIB_HEIGHT)
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, 5, 0, RIB_SPACING).move(y=2.5))
s3d.join(panel, ribs)
s3d.chamfer(panel, CHAMFER_SIZE, angle=1)
