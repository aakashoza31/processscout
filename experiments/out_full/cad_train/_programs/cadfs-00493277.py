import sand3d as s3d
import math

LENGTH = 101.6
HEIGHT = 76.2
DEPTH = 25.4
DRAFT_ANGLE = 10

block = s3d.extrude("DraftedBlock", s3d.rect(LENGTH, HEIGHT), DEPTH, taper=DRAFT_ANGLE, both=True)
block = s3d.at(block, z=DEPTH / 2)
