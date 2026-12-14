import sand3d as s3d

BASE_LENGTH = 100.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FIN_HEIGHT = 20.0
FIN_THICKNESS = 2.0
FIN_SPACING = 8.0
CHANNEL_WIDTH = 15.0
CHANNEL_HEIGHT = 10.0
CHANNEL_THICKNESS = 3.0
CHANNEL_CHAMFER = 0.5
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=2.5)
vertical = s3d.at(s3d.box("channel vertical", CHANNEL_WIDTH, 45.0, CHANNEL_HEIGHT), y=19.0, z=0.0)
horizontal = s3d.at(s3d.box("channel horizontal", 65.0, CHANNEL_WIDTH, CHANNEL_HEIGHT), x=25.0, y=34.0, z=0.0)
return_block = s3d.at(s3d.box("channel return", CHANNEL_WIDTH, 45.0, CHANNEL_HEIGHT), x=50.0, y=19.0, z=0.0)
s3d.join(base, vertical, horizontal, return_block)
fin = s3d.box("fin wall", FIN_THICKNESS, 150.0, FIN_HEIGHT)
s3d.fillet(fin, FILLET_RADIUS)
fin = s3d.at(fin, y=44.0, z=7.5)
s3d.join(base, fin)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=(6.25, -29.5), depth=35.0)
s3d.transform(base, y=-39.5)
