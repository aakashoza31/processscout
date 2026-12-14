import sand3d as s3d

BLOCK_LENGTH = 100
BLOCK_WIDTH = 80
BLOCK_HEIGHT = 30
CHANNEL_THICKNESS = 10
RIB_THICKNESS = 5
CHAMFER_SIZE = 2

plate = s3d.extrude("Plate", s3d.poly([(-43.75, -33.75), (46.25, -33.75), (46.25, 34.25), (44.25, 36.25), (-43.75, 36.25)]), BLOCK_HEIGHT)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, BLOCK_HEIGHT), x=-43.75, y=-33.75, z=15)
s3d.join(plate, rib)