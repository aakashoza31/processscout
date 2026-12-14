import sand3d as s3d
import math

CAP_DIAMETER = 80.0
CAP_HEIGHT = 25.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
VENT_SLOT_LENGTH = 12.0
VENT_SLOT_WIDTH = 2.0
NUM_VENT_SLOTS = 8
CHAMFER_DISTANCE = 2.0
SEAL_LIP_HEIGHT = 3.0
SEAL_LIP_THICKNESS = 1.5

outer_radius = CAP_DIAMETER / 2
inner_radius = (CAP_DIAMETER - 2 * WALL_THICKNESS) / 2
rib_outer_radius = CAP_DIAMETER / 2 + RIB_WIDTH / 2
rib_inner_radius = CAP_DIAMETER / 2 - RIB_WIDTH / 2
seal_lip_radius = inner_radius + SEAL_LIP_THICKNESS
outer_straight_height = CAP_HEIGHT - CHAMFER_DISTANCE
r_center = CAP_DIAMETER / 2 - VENT_SLOT_LENGTH / 2 - WALL_THICKNESS / 2
cutter_height = CAP_HEIGHT + WALL_THICKNESS * 2

body = s3d.extrude("Cap", s3d.circle(CAP_DIAMETER), outer_straight_height)
taper = s3d.extrude("Top chamfer", s3d.circle(CAP_DIAMETER), CHAMFER_DISTANCE, taper=45)
taper = s3d.at(taper, z=outer_straight_height)
s3d.join(body, taper)
flange = s3d.extrude("Flange", s3d.circle(rib_outer_radius * 2), RIB_HEIGHT)
s3d.hole(flange, rib_inner_radius * 2)
s3d.join(body, flange)
cavity = s3d.extrude("Interior cutter", s3d.circle(inner_radius * 2), CAP_HEIGHT - SEAL_LIP_HEIGHT)
s3d.cut(body, cavity)
seal = s3d.extrude("Seal lip", s3d.circle(seal_lip_radius * 2), SEAL_LIP_HEIGHT)
seal = s3d.at(seal, z=CAP_HEIGHT - SEAL_LIP_HEIGHT)
s3d.join(body, seal)
slot = s3d.box("Vent slot cutter", VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, cutter_height)
slots = s3d.at(slot, on=s3d.ring(NUM_VENT_SLOTS, r_center), y=-VENT_SLOT_WIDTH / 2, z=(CAP_HEIGHT-cutter_height)/2)
s3d.cut(body, slots)