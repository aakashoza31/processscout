import sand3d as s3d

BASE_LENGTH = 1290.0
BASE_WIDTH = 75.0
BASE_DEPTH = 72.0
END_BLOCK_LENGTH = 50.0
END_BLOCK_WIDTH = 50.0
END_BLOCK_DEPTH = 50.0
END_OVERLAP = 25.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_DEPTH)
left_block = s3d.box("LeftEnd", END_BLOCK_LENGTH, END_BLOCK_WIDTH, END_BLOCK_DEPTH)
left_block = s3d.at(left_block, x=-BASE_LENGTH / 2, z=(BASE_DEPTH - END_BLOCK_DEPTH) / 2)
right_block = s3d.box("RightEnd", END_BLOCK_LENGTH, END_BLOCK_WIDTH, END_BLOCK_DEPTH)
right_block = s3d.at(right_block, x=BASE_LENGTH / 2, z=(BASE_DEPTH - END_BLOCK_DEPTH) / 2)
s3d.join(base, left_block, right_block)
