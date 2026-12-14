import sand3d as s3d

PANEL_SIZE = 80.0
PANEL_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
EDGE_CLEARANCE = 10.0
HOLE_TRIANGLE_SIDE = 8.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 2.0
OVERLAP = 0.2

panel = s3d.extrude("panel", s3d.rect(PANEL_SIZE, PANEL_SIZE, r=FILLET_RADIUS), PANEL_THICKNESS)
rib_profile = s3d.rect(PANEL_SIZE + 2 * RIB_WIDTH, PANEL_SIZE + 2 * RIB_WIDTH).chamfer if False else s3d.rect(PANEL_SIZE + 2 * RIB_WIDTH, PANEL_SIZE + 2 * RIB_WIDTH)
rib = s3d.extrude("peripheral rib", rib_profile, RIB_HEIGHT)
rib = s3d.at(rib, z=PANEL_THICKNESS - OVERLAP)
rib_inner = s3d.extrude("rib opening", s3d.rect(PANEL_SIZE, PANEL_SIZE), RIB_HEIGHT + 2 * OVERLAP)
rib_inner = s3d.at(rib_inner, z=PANEL_THICKNESS - OVERLAP - OVERLAP)
rib = s3d.cut(rib, rib_inner)
s3d.join(panel, rib)