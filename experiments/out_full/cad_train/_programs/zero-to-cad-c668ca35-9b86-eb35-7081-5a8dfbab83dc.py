import sand3d as s3d
COVER_DIAMETER = 80.0
COVER_HEIGHT = 40.0
WALL_THICKNESS = 3.0
NUM_STEPS = 6
RIM_EXTENSION = 5.0
RIM_THICKNESS = 4.0
LATCH_WIDTH = 12.0
LATCH_HEIGHT = 8.0
LATCH_DEPTH = 6.0
LATCH_HOLE_DIAMETER = 3.0
CHAMFER_SIZE = 1.0
body = s3d.revolve("cover", [(37, 0), (40, 0), (32, 40), (29, 40), (37, 0)])
body = s3d.transform(body, x=-1.5)
rim = s3d.cylinder("rim", 74, RIM_THICKNESS)
rim = s3d.at(rim, x=-1.5, z=COVER_HEIGHT)
s3d.join(body, rim)
latch = s3d.box("latch", LATCH_WIDTH, LATCH_HEIGHT, LATCH_DEPTH)
latch = s3d.at(latch, x=35.5, y=0, z=38)
s3d.join(body, latch)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)