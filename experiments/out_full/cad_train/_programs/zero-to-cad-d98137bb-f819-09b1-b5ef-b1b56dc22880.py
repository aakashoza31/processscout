import sand3d as s3d

BOX_WIDTH = 80
BOX_DEPTH = 12
BOX_HEIGHT = 60
RIB_CENTER_X = -10
RIB_WIDTH = 10
RIB_HEIGHT = 20
RIB_DEPTH = 2

box = s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=RIB_CENTER_X, y=-(BOX_DEPTH / 2 + RIB_DEPTH / 2), z=(BOX_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(box, rib)