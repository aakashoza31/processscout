import sand3d as s3d
import math

SIDE = 177.8
OUTER_HEIGHT = 6.35
INNER_HEIGHT = 12.7
TRANSITION_START = 38.1

# The target is a solid square plinth with a gently curved, inward-rising roof.
# Approximate its smoothly changing square roof with a tapering extrusion.
solid = s3d.extrude("SweptSolid", s3d.rect(SIDE, SIDE), INNER_HEIGHT, taper=0)
