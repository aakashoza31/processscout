import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 4.0
HOLE_DIAMETER = 2.5
CLEARANCE_EXTRA = 0.3
HOLE_SPACING = 6.0
CHAMFER_WIDTH = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0

plate = s3d.box("BasePlate", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER + CLEARANCE_EXTRA, on=s3d.grid(8, 1, HOLE_SPACING))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), PANEL_THICKNESS, on=plate.face("top").move(y=PANEL_HEIGHT / 2 - RIB_HEIGHT / 2))
s3d.chamfer(rib, CHAMFER_WIDTH, edges="top")
s3d.join(plate, rib)