import sand3d as s3d

PLATE_WIDTH = 160
PLATE_HEIGHT = 100
PLATE_THICKNESS = 1.2
LARGE_BLOCK_WIDTH = 55 - 1
LARGE_BLOCK_HEIGHT = 48 - (-60)
LARGE_BLOCK_DEPTH = 16
SMALL_BLOCK_WIDTH = 100 - 60
SMALL_BLOCK_HEIGHT = 4 - (-17)
SMALL_BLOCK_DEPTH = 10
SMALL_HOLE_DIAMETER = 1.75 * 2
HOLE_DIAMETER = 2 * 2

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), x=10, y=5)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=[(-67.5, 49.5), (-67.5, -39.5)])
s3d.hole(plate, HOLE_DIAMETER, on=[(76.95, 42.8), (76.1, -33.8), (41.2, 40.8), (40.8, -31)])
large_block = s3d.at(s3d.box("large block", LARGE_BLOCK_WIDTH, LARGE_BLOCK_HEIGHT, LARGE_BLOCK_DEPTH), x=-18, y=-1, z=PLATE_THICKNESS)
small_block = s3d.at(s3d.box("small block", SMALL_BLOCK_WIDTH, SMALL_BLOCK_HEIGHT, SMALL_BLOCK_DEPTH), x=-70, y=-1.5, z=PLATE_THICKNESS)
s3d.join(plate, large_block, small_block)