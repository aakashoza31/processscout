import sand3d as s3d

HOLDER_LENGTH = 90.0
HOLDER_WIDTH = 60.0
HOLDER_HEIGHT = 15.0
SHELL_THICKNESS = 2.0
CLEARANCE = 2.0
PCB_LENGTH = 80.0
PCB_WIDTH = 50.0
PCB_THICKNESS = 1.5
TAB_WIDTH = 12.0
TAB_THICKNESS = 4.0
TAB_HOLE_DIAMETER = 2.0
CHAMFER_DISTANCE = 0.5

cavity = s3d.box("cavity", HOLDER_LENGTH - 2 * SHELL_THICKNESS, HOLDER_WIDTH - 2 * SHELL_THICKNESS, HOLDER_HEIGHT + SHELL_THICKNESS + TAB_THICKNESS)
holder = s3d.box("holder", HOLDER_LENGTH, HOLDER_WIDTH, HOLDER_HEIGHT)
s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(holder, cavity)
tab = s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, HOLDER_HEIGHT)
tab = s3d.at(tab, x=HOLDER_LENGTH / 2 + TAB_THICKNESS / 2 - 0.01)
other_tab = s3d.transform(s3d.copy(tab), mirror="x")
s3d.join(holder, tab, other_tab)
frames = [s3d.Frame((side * (HOLDER_LENGTH / 2 + TAB_THICKNESS / 2), y, HOLDER_HEIGHT / 2), normal=(side, 0, 0)) for side in (-1, 1) for y in (-TAB_WIDTH / 4, TAB_WIDTH / 4)]
s3d.hole(holder, TAB_HOLE_DIAMETER, on=frames)
s3d.chamfer(holder, CHAMFER_DISTANCE)
