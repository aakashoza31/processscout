import sand3d as s3d

COVER_WIDTH = 70.0
COVER_HEIGHT = 50.0
COVER_DEPTH = 6.0
SHELL_THICKNESS = 1.2
CORNER_RADIUS = 5.0
TAB_WIDTH = 30.0
TAB_DEPTH = 40.0
TAB_HEIGHT = 12.0
CHAMFER_DIST = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0

shell = s3d.extrude("CoverShell", s3d.rect(COVER_WIDTH, COVER_HEIGHT, chamfer=CHAMFER_DIST), COVER_DEPTH)
cavity = s3d.extrude("Cavity", s3d.rect(COVER_WIDTH - 2 * SHELL_THICKNESS, COVER_HEIGHT - 2 * SHELL_THICKNESS, chamfer=CHAMFER_DIST), COVER_DEPTH - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(shell, cavity)
tab = s3d.extrude("MountingTab", s3d.rect(TAB_WIDTH, TAB_DEPTH, chamfer=CHAMFER_DIST), TAB_HEIGHT)
tab = s3d.at(tab, z=COVER_DEPTH)
s3d.join(shell, tab)
s3d.hole(shell, HOLE_DIAMETER, depth=COVER_DEPTH + TAB_HEIGHT, on=s3d.grid(2, 1, HOLE_SPACING).move(z=COVER_DEPTH + TAB_HEIGHT))