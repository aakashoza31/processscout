import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 100
PANEL_THICKNESS = 4
RIB_HEIGHT = 3
RIB_LENGTH = 70
RIB_WIDTH = 30
HOLE_DIAMETER = 5
CHAMFER_SIZE = 0.5

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
rib_profile = s3d.poly([(-35, -15), (35, -15), s3d.arc(center=(35, -13), r=2, start=270, end=360), (35, -10), s3d.arc(center=(35, -10), r=2, start=270, end=360), (35, 10), (-35, 15)])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT, on=panel.face("top"))
s3d.join(panel, rib)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(4, 1, 20).move(y=-40))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(3, 1, 20).move(y=-28))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(4, 1, 20).move(y=-16))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(1, 1).move(y=-4))
s3d.chamfer(panel, CHAMFER_SIZE, edges="side", angle=1)
