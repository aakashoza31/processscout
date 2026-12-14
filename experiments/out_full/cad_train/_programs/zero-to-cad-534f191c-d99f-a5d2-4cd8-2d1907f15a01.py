import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 15.0
WALL_THICKNESS = 2.0
BORE_DIAMETER = 15.0
OUTER_FILLET = 2.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 4.0
NUM_SLOTS = 12
pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.fillet(pulley, OUTER_FILLET, edges="top bottom")
s3d.hole(pulley, BORE_DIAMETER)
s3d.pocket(pulley, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=PULLEY_WIDTH - 2 * WALL_THICKNESS, on=pulley.face("top").offset(-WALL_THICKNESS))
slot = s3d.box("Radial slot", SLOT_WIDTH, PULLEY_WIDTH, SLOT_DEPTH)
s3d.cut(pulley, s3d.at(slot, on=s3d.ring(NUM_SLOTS, OUTER_DIAMETER / 2 - SLOT_DEPTH / 2)))