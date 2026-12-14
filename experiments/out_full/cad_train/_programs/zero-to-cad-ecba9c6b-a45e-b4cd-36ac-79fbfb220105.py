import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 5.0
OCTAGON_RADIUS = 4.0
CHAMFER_SIZE = 0.5
MARGIN_X = 8.0
MARGIN_Y = 8.0
LATTICE_SPACING_X = 12.0
LATTICE_SPACING_Y = 12.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
frames_a = s3d.grid(6, 1, LATTICE_SPACING_X).move(x=-2, y=-17, z=PANEL_THICKNESS).turn(rz=22.5)
frames_b = s3d.grid(5, 1, LATTICE_SPACING_X).move(x=-2, y=-5, z=PANEL_THICKNESS).turn(rz=22.5)
frames_c = s3d.grid(6, 1, LATTICE_SPACING_X).move(x=-2, y=7, z=PANEL_THICKNESS).turn(rz=22.5)
s3d.pocket(panel, s3d.polygon(8, 2 * OCTAGON_RADIUS), depth=PANEL_THICKNESS, on=frames_a)
s3d.pocket(panel, s3d.polygon(8, 2 * OCTAGON_RADIUS), depth=PANEL_THICKNESS, on=frames_b)
s3d.pocket(panel, s3d.polygon(8, 2 * OCTAGON_RADIUS), depth=PANEL_THICKNESS, on=frames_c)