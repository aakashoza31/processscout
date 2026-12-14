import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 2
RAISED_LENGTH = 5
RAISED_WIDTH = 5
RAISED_HEIGHT = 1

base = s3d.box("mesh", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
raised = s3d.at(s3d.box("raised", RAISED_LENGTH, RAISED_WIDTH, RAISED_HEIGHT), z=BOX_HEIGHT)
s3d.join(base, raised)