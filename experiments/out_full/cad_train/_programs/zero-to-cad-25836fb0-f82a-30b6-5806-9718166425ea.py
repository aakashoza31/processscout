import sand3d as s3d

BLOCK_LEN = 80
BLOCK_W = 30
BLOCK_H = 15
TOP_PROTRUSION = 5

part = s3d.extrude("profile_extrusion", s3d.poly([(-BLOCK_LEN / 2, -BLOCK_W / 2), (BLOCK_LEN / 2, -BLOCK_W / 2), (BLOCK_LEN / 2, BLOCK_W / 2), (0, BLOCK_W / 2 + TOP_PROTRUSION), (-BLOCK_LEN / 2, BLOCK_W / 2)]), BLOCK_H)