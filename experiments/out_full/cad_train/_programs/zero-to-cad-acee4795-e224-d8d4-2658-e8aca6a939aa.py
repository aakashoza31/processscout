import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 5
SHELL_THICKNESS = 0.5

outer = s3d.box("outer shell", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
inner = s3d.at(s3d.box("cavity tool", BOX_WIDTH - 2 * SHELL_THICKNESS, BOX_DEPTH - 2 * SHELL_THICKNESS, BOX_HEIGHT - SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(outer, inner)