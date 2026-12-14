import sand3d as s3d
import math

NUM_TEETH = 20
MODULE = 2.0
PITCH_DIAMETER = MODULE * NUM_TEETH
PITCH_RADIUS = PITCH_DIAMETER / 2.0
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
OUTER_RADIUS = PITCH_RADIUS + ADDENDUM
ROOT_RADIUS = PITCH_RADIUS - DEDENDUM
CIRCULAR_PITCH = math.tau * PITCH_RADIUS
TOOTH_WIDTH = (CIRCULAR_PITCH / NUM_TEETH) * 0.6
RELIEF_DEPTH = 0.5
RELIEF_WIDTH = TOOTH_WIDTH * 0.8
CHAMFER_SIZE = 0.3
SHAFT_HOLE_DIAMETER = 6.0
CUTTER_EXTRA_DEPTH = RELIEF_DEPTH
BORE_CUTTER_LENGTH = OUTER_RADIUS * 2.0 + SHAFT_HOLE_DIAMETER

body = s3d.extrude("Revolved body", s3d.circle(OUTER_RADIUS * 2), TOOTH_WIDTH, both=True)
s3d.transform(body, rx=90)
root_cutter = s3d.at(s3d.cylinder("Root opening", ROOT_RADIUS * 2, TOOTH_WIDTH + CHAMFER_SIZE * 2), z=-(TOOTH_WIDTH + CHAMFER_SIZE * 2) / 2)
s3d.cut(body, root_cutter)
relief_cutter = s3d.extrude("Root relief", s3d.circle((ROOT_RADIUS + RELIEF_DEPTH / 2) * 2), RELIEF_WIDTH, both=True)
s3d.transform(relief_cutter, rx=90)
s3d.cut(body, relief_cutter)
bore = s3d.extrude("Shaft hole", s3d.circle(SHAFT_HOLE_DIAMETER), BORE_CUTTER_LENGTH, both=True)
s3d.transform(bore, ry=90)
s3d.cut(body, bore)
s3d.chamfer(body, CHAMFER_SIZE, angle=20)
