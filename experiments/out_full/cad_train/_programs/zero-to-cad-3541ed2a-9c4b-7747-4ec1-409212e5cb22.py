import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 60.0
CORE_THICKNESS = 8.0
SKIN_THICKNESS = 2.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.2
HOLE_SPACING = 15.0
HOLE_COUNT = 5
EDGE_CHAMFER = 0.5
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 4.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=EDGE_CHAMFER), CORE_THICKNESS)
rib_outline = s3d.poly([
    s3d.arc(center=(RIB_WIDTH / 2, 0), r=RIB_HEIGHT / 2, start=-90, end=90),
    s3d.arc(center=(-RIB_WIDTH / 2, 0), r=RIB_HEIGHT / 2, start=90, end=270),
])
rib = s3d.at(s3d.extrude("rib", rib_outline, RIB_THICKNESS), z=CORE_THICKNESS)
s3d.join(panel, rib)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING), depth=CORE_THICKNESS + RIB_THICKNESS + SKIN_THICKNESS)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH + SKIN_THICKNESS, SLOT_LENGTH, SLOT_WIDTH), x=-PANEL_WIDTH / 2 + (SLOT_DEPTH + SKIN_THICKNESS) / 2, z=CORE_THICKNESS / 2)
s3d.cut(panel, slot)