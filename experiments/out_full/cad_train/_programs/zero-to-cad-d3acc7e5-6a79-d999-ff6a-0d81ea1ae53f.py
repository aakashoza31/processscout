import sand3d as s3d
import math

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 3.0
HINGE_RADIUS = 6.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 2.0
MARGIN = 10.0
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_DISTANCE = LEAF_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))

leaf = s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_DISTANCE), LEAF_THICKNESS)
leaf = s3d.at(leaf, z=RIB_HEIGHT)
leaf = s3d.hole(leaf, 2 * HINGE_RADIUS, on=(LEAF_LENGTH / 2 - HINGE_RADIUS - 5, 0))
slot_x = -LEAF_LENGTH / 2 + SLOT_LENGTH / 2 + 5
leaf = s3d.pocket(leaf, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=LEAF_THICKNESS, on=s3d.Frame((slot_x, 0, RIB_HEIGHT + LEAF_THICKNESS)))
ribs = s3d.extrude("ribs", s3d.rect(RIB_WIDTH, LEAF_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
ribs = s3d.at(ribs, x=-(LEAF_LENGTH / 2 - RIB_WIDTH / 2 - 5))
ribs_right = s3d.at(s3d.copy(ribs), x=LEAF_LENGTH / 2 - RIB_WIDTH / 2 - 5)
leaf = s3d.join(leaf, ribs, ribs_right)
hole_pitch = (LEAF_LENGTH - 2 * MARGIN) / 3
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.grid(4, 1, hole_pitch), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))