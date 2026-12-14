import sand3d as s3d

BOX_LENGTH = 80
BOX_WIDTH = 15
BOX_HEIGHT = 30
RIB_LENGTH = 70
RIB_WIDTH = 7
RIB_HEIGHT = 5
HOLE_DIAMETER = 4

body = s3d.box("Part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BOX_HEIGHT)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=[(30, 0), (-30, 0)])