import sand3d as s3d
import math

CLIP_WIDTH = 80.0
CLIP_DEPTH = 30.0
CLIP_THICKNESS = 5.0
V_GROOVE_ANGLE = 60.0
V_GROOVE_DEPTH = 2.5
POCKET_WIDTH = 30.0
POCKET_DEPTH = 15.0
POCKET_RECESS_DEPTH = 3.0
THROUGH_HOLE_DIAMETER = 8.0
THROUGH_HOLE_OFFSET_Y = -CLIP_DEPTH / 4
EDGE_CHAMFER = 0.8

plate = s3d.extrude("Clip", s3d.poly([(-39.2, -15), (39.2, -15), (40, -14.2), (40, 14.2), (39.2, 15), (-39.2, 15), (-40, 14.2), (-40, -14.2)]), CLIP_THICKNESS)
v_half_width = V_GROOVE_DEPTH * math.tan(math.radians(V_GROOVE_ANGLE / 2))
groove = s3d.extrude("V groove cutter", s3d.poly([(-v_half_width, 0), (0, -V_GROOVE_DEPTH), (v_half_width, 0)]), CLIP_THICKNESS + CLIP_THICKNESS - (CLIP_THICKNESS - V_GROOVE_DEPTH), on=s3d.Frame((0, 0, CLIP_THICKNESS - V_GROOVE_DEPTH)))
plate = s3d.cut(plate, groove)
pocket = s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_DEPTH), CLIP_THICKNESS)
pocket = s3d.at(pocket, z=CLIP_THICKNESS - POCKET_RECESS_DEPTH)
plate = s3d.cut(plate, pocket)
s3d.hole(plate, THROUGH_HOLE_DIAMETER, on=(0, THROUGH_HOLE_OFFSET_Y))