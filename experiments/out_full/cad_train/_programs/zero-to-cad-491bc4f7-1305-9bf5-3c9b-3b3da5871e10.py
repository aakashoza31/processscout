import sand3d as s3d
import math

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
OPENING_WIDTH = 40.0
OPENING_HEIGHT = 30.0
GUSSET_WIDTH = 20.0
GUSSET_HEIGHT = 20.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
CHAMFER_DISTANCE = 0.5

diagonal_length = math.hypot(OPENING_WIDTH, OPENING_HEIGHT)
plate = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), BRACKET_THICKNESS)
s3d.cut(plate, opening)
gusset = s3d.extrude("gusset", s3d.poly([(-BRACKET_WIDTH / 2, -BRACKET_HEIGHT / 2), (-OPENING_WIDTH / 2, -OPENING_HEIGHT / 2), (-BRACKET_WIDTH / 2, -OPENING_HEIGHT / 2)]), BRACKET_THICKNESS)
s3d.join(plate, gusset)
rib_a = s3d.at(s3d.box("rib_a", RIB_WIDTH, diagonal_length, RIB_THICKNESS), x=(OPENING_WIDTH - OPENING_HEIGHT) / 2, z=BRACKET_THICKNESS, rz=45)
rib_b = s3d.at(s3d.box("rib_b", RIB_WIDTH, diagonal_length, RIB_THICKNESS), x=-(OPENING_WIDTH - OPENING_HEIGHT) / 2, z=BRACKET_THICKNESS, rz=-45)
s3d.join(plate, rib_a, rib_b)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")