import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 7
SHELL_THICKNESS = 5

box = s3d.extrude("box", s3d.rect(BOX_WIDTH, BOX_DEPTH), BOX_HEIGHT)
s3d.pocket(box, s3d.rect(BOX_WIDTH - 2 * SHELL_THICKNESS, BOX_DEPTH - 2 * SHELL_THICKNESS), depth=BOX_HEIGHT - SHELL_THICKNESS, on=box.face("top"))