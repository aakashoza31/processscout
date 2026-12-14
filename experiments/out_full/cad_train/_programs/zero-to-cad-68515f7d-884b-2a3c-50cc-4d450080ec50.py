import sand3d as s3d

BOX_WIDTH = 200
BOX_HEIGHT = 200
BOX1_ANGLE = -30
BOX2_ANGLE = 30

box1 = s3d.at(s3d.extrude("Box 1", s3d.rect(BOX_WIDTH, BOX_WIDTH), BOX_HEIGHT), rz=BOX1_ANGLE)
box2 = s3d.at(s3d.extrude("Box 2", s3d.rect(BOX_WIDTH, BOX_WIDTH), BOX_HEIGHT), rz=BOX2_ANGLE)
sector = s3d.intersect(box1, box2)
