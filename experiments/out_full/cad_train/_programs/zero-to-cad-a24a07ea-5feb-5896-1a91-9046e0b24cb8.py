import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 1.5
RIB_CENTER_Y = 8.0
M4_HOLE_DIA = 3.3
HOLE_COUNT = 6
HOLE_SPACING = 12.0
CHAMFER_DIST = 0.5

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_DIST), PANEL_THICKNESS)
s3d.hole(panel, M4_HOLE_DIA, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=-PANEL_HEIGHT / 4))
rib_profile = s3d.poly([(-RIB_WIDTH / 2, 0), (RIB_WIDTH / 2, 0), (RIB_WIDTH / 2, RIB_HEIGHT - RIB_WIDTH / 2), s3d.arc(center=(0, RIB_HEIGHT - RIB_WIDTH / 2), r=RIB_WIDTH / 2, start=0, end=180), (-RIB_WIDTH / 2, 0)])
