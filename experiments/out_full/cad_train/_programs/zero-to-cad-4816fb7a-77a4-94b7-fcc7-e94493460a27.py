import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 80
PANEL_THICKNESS = 4
RIB_WIDTH = 20
RIB_HEIGHT = 2
HOLE_DIAMETER = 4
HOLE_DEPTH = 2.5
HOLE_COUNT = 8
HOLE_EDGE_MARGIN = 10
CHAMFER_SIZE = 0.5

HOLE_SPACING = (PANEL_WIDTH - 2 * HOLE_EDGE_MARGIN) / (HOLE_COUNT - 1)
RIB_SHOULDER_HEIGHT = RIB_HEIGHT - CHAMFER_SIZE

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
rib_shoulder = s3d.at(
    s3d.extrude("Rib shoulder", s3d.rect(PANEL_WIDTH, RIB_WIDTH), RIB_SHOULDER_HEIGHT),
    z=PANEL_THICKNESS,
)
rib_bevel = s3d.at(
    s3d.extrude("Rib bevel", s3d.rect(PANEL_WIDTH, RIB_WIDTH), CHAMFER_SIZE, taper=45),
    on=rib_shoulder.face("top"),
)
s3d.join(panel, rib_shoulder, rib_bevel)
s3d.hole(
    panel,
    HOLE_DIAMETER,
    depth=HOLE_DEPTH,
    on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=PANEL_THICKNESS + RIB_HEIGHT),
)