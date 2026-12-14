import sand3d as s3d

WIDTH = 584.2
HEIGHT = 889.0
THICKNESS = 12.7
BORDER = 9.525
RECESS_DEPTH = 6.35

panel = s3d.extrude("recessed_panel", s3d.rect(WIDTH, HEIGHT), THICKNESS, both=True)
s3d.pocket(panel, s3d.rect(WIDTH - 2 * BORDER, HEIGHT - 2 * BORDER), depth=RECESS_DEPTH, on=panel.face("top"))
s3d.at(panel, rx=-90, z=HEIGHT / 2)