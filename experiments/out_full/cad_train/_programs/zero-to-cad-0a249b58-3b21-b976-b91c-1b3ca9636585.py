import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
OUTER_FILLET_RADIUS = 5.0
EDGE_CHAMFER = 0.5
SENSOR_HOLE_DIAMETER = 3.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=OUTER_FILLET_RADIUS), PANEL_THICKNESS)
panel = s3d.at(panel, z=RIB_THICKNESS)
s3d.hole(panel, SENSOR_HOLE_DIAMETER, on=(-PANEL_WIDTH / 2 + 8.0, -PANEL_HEIGHT / 2 + 8.0))
s3d.chamfer(panel, EDGE_CHAMFER, edges=["top", "bottom"])
rib = s3d.at(s3d.box("Backside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=-PANEL_HEIGHT / 2 + RIB_HEIGHT / 2 + 5.0)
s3d.join(panel, rib)