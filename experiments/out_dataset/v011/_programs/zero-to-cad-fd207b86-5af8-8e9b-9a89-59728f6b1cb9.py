import sand3d as s3d
import math

LEG1_LENGTH = 80.0
LEG2_LENGTH = 70.0
LEG_THICKNESS = 12.0
LEG_WIDTH = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SLOT_OFFSET = 15.0
CHAMFER = 2.0

bracket_profile = s3d.poly([(-35.0, -40.0), (45.0, -40.0), (45.0, -20.0), (-25.0, -20.0), (-25.0, 40.0), (-45.0, 40.0), (-45.0, -30.0), (-35.0, -30.0)], chamfer=CHAMFER)
bracket = s3d.extrude("LBracket", bracket_profile, LEG_THICKNESS)
gusset = s3d.at(s3d.extrude("gusset", s3d.rect(LEG_THICKNESS * 0.5, LEG_THICKNESS * 0.5), LEG_WIDTH, taper=-math.degrees(math.atan((LEG_THICKNESS * 0.9 - LEG_THICKNESS * 0.5) / (2 * LEG_WIDTH)))), x=-35.0, y=-30.0, z=LEG_THICKNESS / 2)
s3d.join(bracket, gusset)