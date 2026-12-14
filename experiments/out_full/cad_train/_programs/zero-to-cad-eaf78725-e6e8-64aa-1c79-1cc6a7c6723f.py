import sand3d as s3d

BOX_WIDTH = 1
BOX_DEPTH = 1
BOX_HEIGHT = 1
CYLINDER_CENTER_X = 0.5
CYLINDER_CENTER_Y = 0.5
CYLINDER_RADIUS = 0.3
CYLINDER_HEIGHT = 1

box = s3d.at(s3d.box("result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), x=-0.15, y=-0.15)
cylinder = s3d.at(s3d.cylinder("cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), x=CYLINDER_CENTER_X - 0.15, y=CYLINDER_CENTER_Y - 0.15, z=0.5)
s3d.join(box, cylinder)