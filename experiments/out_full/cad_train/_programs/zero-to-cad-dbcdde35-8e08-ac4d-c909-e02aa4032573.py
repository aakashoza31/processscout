import sand3d as s3d
import math

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
STEM_RADIUS = 10.0
STEM_HEIGHT = 8.0
POCKET_WIDTH = 12.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 5.0
FILLET_RADIUS = 1.0
POCKET_OFFSET = KNOB_RADIUS - POCKET_WIDTH / 2 - 5.0

knob = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
stem = s3d.at(s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, stem)
pocket = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH + 1.0), x=POCKET_OFFSET, z=0)
s3d.cut(knob, pocket)
s3d.fillet(knob, FILLET_RADIUS, edges="all")