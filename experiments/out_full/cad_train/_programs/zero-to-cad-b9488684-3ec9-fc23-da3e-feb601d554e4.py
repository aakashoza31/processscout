import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
TAPER = 5.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 20.0
TAP_DIAMETER = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_MARGIN = 8.0
SLOT_DEPTH = BLOCK_HEIGHT + 2.0

block = s3d.extrude("JointBlock", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT,
                    taper=math.degrees(math.atan(TAPER / BLOCK_HEIGHT)))
s3d.chamfer(block, CHAMFER_SIZE, edges="top")
s3d.pocket(block, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH,
           on=s3d.Frame((17, 0, BLOCK_HEIGHT)))
s3d.pocket(block, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH,
           on=s3d.Frame((-17, 0, BLOCK_HEIGHT)))
s3d.hole(block, TAP_DIAMETER, depth=BOSS_HEIGHT + 0.5,
         on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))