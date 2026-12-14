import sand3d as s3d
import math

MODULE = 2.0
NUM_TEETH = 20
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
PITCH_DIA = MODULE * NUM_TEETH
OUTER_DIA = PITCH_DIA + 2 * ADDENDUM
ROOT_DIA = PITCH_DIA - 2 * DEDENDUM
THICKNESS = 10.0
RIM_WIDTH = 5.0
BORE_DIA = 10.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 30.0
ROOT_FILLET = 0.5
EDGE_CHAMFER = 0.8

outer_radius = OUTER_DIA / 2
root_radius = ROOT_DIA / 2
bore_radius = BORE_DIA / 2
pitch = math.pi * PITCH_DIA / NUM_TEETH
space_width = pitch / 2
slot_length = outer_radius - root_radius
cutter_depth = THICKNESS + 2 * EDGE_CHAMFER

g = s3d.cylinder("Gear", 2 * (outer_radius + RIM_WIDTH), THICKNESS)
slots = s3d.extrude("Tooth spaces", s3d.rect(slot_length, space_width), cutter_depth)
slots = s3d.at(slots, x=(root_radius + outer_radius) / 2, z=-EDGE_CHAMFER, on=s3d.ring(NUM_TEETH, 0))
g = s3d.cut(g, slots)
s3d.hole(g, BORE_DIA)
keyway = s3d.extrude("Keyway", s3d.rect(KEYWAY_WIDTH, KEYWAY_DEPTH), cutter_depth)
keyway = s3d.at(keyway, x=bore_radius + KEYWAY_DEPTH / 2, z=-EDGE_CHAMFER)
g = s3d.cut(g, keyway)
s3d.fillet(g, ROOT_FILLET)
s3d.chamfer(g, EDGE_CHAMFER)
