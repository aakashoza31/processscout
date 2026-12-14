import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 20
SHELL_THICKNESS = 2
HOLE_DIAMETER = 4

box = s3d.box("Hollow box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.fillet(box, SHELL_THICKNESS, edges="all")
s3d.shell(box, SHELL_THICKNESS, open=None)
s3d.hole(box, HOLE_DIAMETER, on=s3d.Frame((BOX_WIDTH / 2, 0, BOX_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))