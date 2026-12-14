import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 4
HOLE_DIAMETER = 3.2
HOLE_SPACING = 10
HOLE_COUNT = 6
FLANGE_OVERHANG = 5
FLANGE_WIDTH = 20
FLANGE_THICKNESS = 6
FLANGE_CHAMFER = 1
RIB_WIDTH = 5
RIB_DEPTH = 2

panel = s3d.extrude("panel", s3d.poly([(-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 10), s3d.arc(center=(37.5, 17.5), r=12.75, start=101.31, end=198.43), (-PANEL_WIDTH / 2, PANEL_HEIGHT / 2)]), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-((HOLE_COUNT - 1) * HOLE_SPACING) / 2))
flange = s3d.box("flange", PANEL_WIDTH + 2 * FLANGE_OVERHANG, FLANGE_WIDTH, FLANGE_THICKNESS)
flange = s3d.at(flange, y=PANEL_HEIGHT / 2 + FLANGE_WIDTH / 2, z=PANEL_THICKNESS / 2)
s3d.chamfer(flange, FLANGE_CHAMFER, angle=45)
s3d.join(panel, flange)
rib_length = PANEL_HEIGHT - 20
rib_spacing = PANEL_WIDTH / 3
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_DEPTH), on=s3d.grid(2, 1, rib_spacing), z=-RIB_DEPTH)
s3d.join(panel, ribs)