import sand3d as s3d

PANEL_WIDTH = 541.02
PANEL_HEIGHT = 1193.8
EXTRUSION_DEPTH = 35.56
EXTRUSION_OFFSET = 25.4
SHELL_THICKNESS = 2.54

panel = s3d.extrude("ShelledPanel", s3d.rect(PANEL_WIDTH, EXTRUSION_DEPTH), PANEL_HEIGHT)
cavity = s3d.extrude("cavity", s3d.rect(PANEL_WIDTH - 2 * SHELL_THICKNESS, PANEL_HEIGHT - 2 * SHELL_THICKNESS), EXTRUSION_DEPTH - SHELL_THICKNESS)
cavity = s3d.at(cavity, x=0, y=EXTRUSION_DEPTH / 2, z=PANEL_HEIGHT / 2, rx=90)
s3d.cut(panel, cavity)
