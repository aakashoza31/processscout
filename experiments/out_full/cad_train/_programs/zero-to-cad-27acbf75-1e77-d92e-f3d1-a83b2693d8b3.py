import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 30.0
NUT_HEIGHT = 20.0
MINOR_DIAMETER = 12.0
THREAD_CHAMFER = 0.5
SLOT_LENGTH = 22.0
SLOT_WIDTH = 4.0
INITIAL_CHAMFER = 1.0
FINAL_CHAMFER = 0.5

nut = s3d.extrude("Nut", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.sqrt(3)), NUT_HEIGHT)
s3d.chamfer(nut, INITIAL_CHAMFER, edges="side")
s3d.hole(nut, MINOR_DIAMETER)
s3d.chamfer(nut, FINAL_CHAMFER, edges="top")