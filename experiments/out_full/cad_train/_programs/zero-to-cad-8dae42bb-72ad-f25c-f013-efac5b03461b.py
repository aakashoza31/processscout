import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0
RIB_DEPTH = 2.0
HOLE_DIAMETER = 3.5
CHAMFER_SIZE = 0.2
ROW_SPACING = 12.0
COL_SPACING = 12.0
CONNECTOR_SPACING = 8.0
CUTTER_DEPTH = PANEL_THICKNESS + 2 * RIB_HEIGHT + 2 * CHAMFER_SIZE

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, 2 * RIB_HEIGHT)
ribs = [
    s3d.at(s3d.copy(rib), x=-PANEL_WIDTH / 2 + i * RIB_SPACING, y=-PANEL_HEIGHT / 2 - RIB_DEPTH / 2, z=-RIB_HEIGHT)
    for i in range(9)
] + [
    s3d.at(s3d.copy(rib), x=-PANEL_WIDTH / 2 + i * RIB_SPACING, y=PANEL_HEIGHT / 2 + RIB_DEPTH / 2, z=-RIB_HEIGHT)
    for i in range(9)
] + [
    s3d.at(s3d.copy(rib), x=-PANEL_WIDTH / 2 - RIB_DEPTH / 2, y=-PANEL_HEIGHT / 2 + i * RIB_SPACING, z=-RIB_HEIGHT)
    for i in range(7)
] + [
    s3d.at(s3d.copy(rib), x=PANEL_WIDTH / 2 + RIB_DEPTH / 2, y=-PANEL_HEIGHT / 2 + i * RIB_SPACING, z=-RIB_HEIGHT)
    for i in range(7)
]
s3d.join(panel, ribs, rib)
s3d.hole(panel, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.grid(6, 1, COL_SPACING).move(y=-ROW_SPACING / 2).move(x=-((6 - 1) * COL_SPACING) / 2))
s3d.hole(panel, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.grid(5, 1, COL_SPACING).move(y=ROW_SPACING / 2).move(x=-((5 - 1) * COL_SPACING) / 2))
s3d.hole(panel, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.grid(4, 1, -CONNECTOR_SPACING).move(x=PANEL_WIDTH / 2 - 10))
s3d.chamfer(panel, CHAMFER_SIZE)