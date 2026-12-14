import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
BRACKET_THICKNESS = 5.0
OPENING_WIDTH = 30.0
OPENING_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
PAIR_SPACING = 30.0
GUSSET_THICKNESS = 3.0
GUSSET_LENGTH = 15.0
CHAMFER_DISTANCE = 1.0

plate = s3d.box("bracket", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT)
s3d.at(plate, z=0)
opening = s3d.box("opening", OPENING_WIDTH, BRACKET_THICKNESS + BRACKET_THICKNESS, OPENING_HEIGHT)
s3d.at(opening, z=(BRACKET_HEIGHT - OPENING_HEIGHT) / 2)
s3d.cut(plate, opening)
frames = s3d.grid(2, 3, HOLE_SPACING, PAIR_SPACING, on=s3d.Frame(origin=(0, -BRACKET_THICKNESS / 2, BRACKET_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(plate, HOLE_DIAMETER, on=frames)
gusset_profile = s3d.poly([(-GUSSET_LENGTH / 2, 0), (GUSSET_LENGTH / 2, 0), (GUSSET_LENGTH / 2, BRACKET_HEIGHT)])
gusset = s3d.extrude("gusset", gusset_profile, GUSSET_THICKNESS, on=s3d.Frame(origin=(BRACKET_WIDTH / 2 - GUSSET_THICKNESS, -BRACKET_THICKNESS / 2 + GUSSET_LENGTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(plate, gusset)