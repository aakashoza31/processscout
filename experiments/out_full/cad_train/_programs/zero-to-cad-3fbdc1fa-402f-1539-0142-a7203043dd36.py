import sand3d as s3d
PANEL_WIDTH = 100.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
CORNER_CHAMFER = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = (PANEL_WIDTH - 20.0) / 7
CONNECTOR_HOLE_DIA = 4.0
CONNECTOR_BORE_DIA = 2.5
CONNECTOR_CBORE_DEPTH = 2.0
CONNECTOR_SPACING = 10.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 3.0
POCKET_FILLET = 1.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
BEVEL_SIZE = 12.0
BEVEL_CHAMFER = 0.5
base = s3d.box("Base", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(base, CORNER_CHAMFER, edges="all")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(8, 1, HOLE_SPACING).move(y=PANEL_HEIGHT / 2))
connector_y_start = PANEL_HEIGHT / 2 - 3.5 * CONNECTOR_SPACING
s3d.hole(base, CONNECTOR_HOLE_DIA, on=s3d.grid(8, 1, CONNECTOR_SPACING).move(x=-PANEL_WIDTH / 2 + 5, y=connector_y_start))
# The nominal pocket extends below the plate; its overlapping ribs remove only the shallow interior strips.
rib_count = int((POCKET_HEIGHT - 2 * RIB_WIDTH) // RIB_SPACING) + 1
forbidden = []
for rib_y in (-POCKET_HEIGHT / 2 + RIB_WIDTH, -POCKET_HEIGHT / 2 + RIB_WIDTH + RIB_SPACING):
    tool = s3d.at(s3d.box("Rib cutter", POCKET_WIDTH - 2 * RIB_WIDTH, RIB_WIDTH, POCKET_DEPTH), y=rib_y, z=0)
    s3d.cut(base, tool)
corner = s3d.extrude("Corner polygon", s3d.polygon(4, BEVEL_SIZE), PANEL_THICKNESS)
corner = s3d.at(corner, x=PANEL_WIDTH / 2 - 5, y=PANEL_HEIGHT / 2 - 5, rz=45)
s3d.chamfer(corner, BEVEL_CHAMFER, edges="all")
s3d.join(base, corner)