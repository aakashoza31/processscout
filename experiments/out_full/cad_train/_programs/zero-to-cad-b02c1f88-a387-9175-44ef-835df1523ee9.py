import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
NUT_HEIGHT = 30.0
SHELL_THICKNESS = 5.0
HEX_FLAT_TO_FLAT = 20.0
HEX_DEPTH = 10.0
PIN_HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0

body = s3d.cylinder("Nut", OUTER_DIAMETER, NUT_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, NUT_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
hex_cut = s3d.extrude("HexCut", s3d.polygon(6, 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)), HEX_DEPTH + 0.1)
s3d.cut(body, hex_cut)
s3d.hole(body, PIN_HOLE_DIAMETER)
s3d.chamfer(body, FILLET_RADIUS, angle=30)
