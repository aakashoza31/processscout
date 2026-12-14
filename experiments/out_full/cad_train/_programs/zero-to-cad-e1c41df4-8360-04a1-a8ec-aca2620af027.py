import sand3d as s3d

BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 40.0
BLOCK_THICKNESS = 15.0
ARC_RADIUS = 30.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 8.0
KEYWAY_LENGTH = 35.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_ALONG = 12.0
HOLE_OFFSET_NORMAL = 5.0
CHAMFER_SIZE = 0.8

profile = s3d.poly([(-30, -28.03), (30, -28.03), s3d.arc(center=(0, -8.03), r=36.0555, start=-33.69, end=123.69), (-30, 11.97)])
block = s3d.extrude("Curved block", profile, BLOCK_THICKNESS)
s3d.pocket(block, s3d.rect(KEYWAY_WIDTH, KEYWAY_DEPTH), depth=KEYWAY_LENGTH, on=s3d.Frame((20, -8.03, BLOCK_THICKNESS)))
s3d.hole(block, HOLE_DIAMETER, on=s3d.Frame((0, 3.97, 5), normal=(1, 0, 0)))
s3d.chamfer(block, CHAMFER_SIZE, edges="bottom", angle=30)
