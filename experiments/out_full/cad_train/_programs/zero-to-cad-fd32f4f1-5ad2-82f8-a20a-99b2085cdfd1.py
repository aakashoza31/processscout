import sand3d as s3d
BOX_WIDTH = 80
BOX_DEPTH = 10
BOX_HEIGHT = 40
SHELL_THICKNESS = 2

box = s3d.extrude("ShelledBox", s3d.rect(BOX_WIDTH, BOX_DEPTH), BOX_HEIGHT)
s3d.pocket(box, s3d.rect(BOX_WIDTH - 2 * SHELL_THICKNESS, BOX_DEPTH - 2 * SHELL_THICKNESS), BOX_HEIGHT - SHELL_THICKNESS, on=box.face("top"))