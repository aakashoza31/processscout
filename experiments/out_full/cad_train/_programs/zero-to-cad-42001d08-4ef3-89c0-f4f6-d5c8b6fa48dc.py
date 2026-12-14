import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 4
RIB_EXTENSION = 15
RIB_HEIGHT = 20
M2_HOLE_DIAMETER = 2.2
M2_HOLE_SPACING = 12
M2_HOLE_COUNT = 5
EDGE_CHAMFER = 0.5

panel = s3d.extrude("Panel", s3d.poly([(-32.5, -30), (47.5, -30), (47.5, 30), (-32.5, 30), (-32.5, 10), (-47.5, 10), (-47.5, -10), (-32.5, -10)], chamfer=EDGE_CHAMFER), PANEL_THICKNESS)
s3d.hole(panel, M2_HOLE_DIAMETER, on=s3d.grid(M2_HOLE_COUNT, 1, M2_HOLE_SPACING).move(x=-16.5))