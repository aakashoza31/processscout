import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PULLEY_THICKNESS = 5.0
FLANGE_THICKNESS = 6.0
FLANGE_HEIGHT = 8.0
BORE_DIAMETER = 7.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_OFFSET = 12.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
flange_outer_radius = outer_radius + FLANGE_THICKNESS
rib_count = 22

body = s3d.revolve("Pulley", [(BORE_DIAMETER / 2, 0), (outer_radius, 0), (outer_radius, PULLEY_THICKNESS), (flange_outer_radius, PULLEY_THICKNESS), (flange_outer_radius, PULLEY_THICKNESS + FLANGE_HEIGHT - CHAMFER_SIZE), (flange_outer_radius - CHAMFER_SIZE, PULLEY_THICKNESS + FLANGE_HEIGHT), (BORE_DIAMETER / 2, PULLEY_THICKNESS + FLANGE_HEIGHT)])
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, FLANGE_THICKNESS, RIB_HEIGHT), on=s3d.ring(rib_count, flange_outer_radius - RIB_WIDTH / 2), z=PULLEY_THICKNESS + FLANGE_HEIGHT)
s3d.join(body, ribs)
s3d.hole(body, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET, 0))