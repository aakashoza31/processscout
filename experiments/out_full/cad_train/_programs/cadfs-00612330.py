import sand3d as s3d

BASE_RADIUS = 56.65
BASE_THICKNESS = 10.0
BLOCK_HALF_WIDTH = 21.85
BLOCK_HALF_LENGTH = 28.15
BLOCK_HEIGHT = 25.0
CHAMFER_WIDTH = 30.0

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS)
block_profile = s3d.poly([(-BLOCK_HALF_WIDTH, 0), (BLOCK_HALF_WIDTH, 0), (BLOCK_HALF_WIDTH, BLOCK_HEIGHT), (-BLOCK_HALF_WIDTH + CHAMFER_WIDTH, BLOCK_HEIGHT)])
block = s3d.extrude("RaisedBlock", block_profile, BLOCK_HALF_LENGTH * 2, both=True)
block = s3d.at(block, z=BASE_THICKNESS, rx=90)
s3d.join(base, block)
