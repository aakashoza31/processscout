import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_HEIGHT = 60.0
BRACKET_THICKNESS = 5.0
FLANGE_THICKNESS = 6.0
WEB_INSET = 20.0
WEB_AMPLITUDE = 2.5
NUM_WAVES = 5
RIB_THICKNESS = 3.0
HOLE_CLEARANCE = 7.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 2.5
OVERLAP = 0.5

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_THICKNESS, BRACKET_HEIGHT)
s3d.at(base, y=-1.25)
web_frame = s3d.Frame((0, 3.75, 0), normal=(0, -1, 0), up=(0, 0, 1))
lower_profile = s3d.poly([(-20, 6), (-17.5, 10.8), (-22.5, 15.6), (-17.5, 20.4), (-22.5, 25.2), (-17.5, 30), (20, 30), (20, 6)])
upper_profile = s3d.poly([(-17.5, 30), (-22.5, 34.8), (-17.5, 39.6), (-22.5, 44.4), (-17.5, 49.2), (-20, 54), (20, 54), (20, 30)])
lower_web = s3d.extrude("LowerWeb", lower_profile, RIB_THICKNESS, on=web_frame)
upper_web = s3d.extrude("UpperWeb", upper_profile, RIB_THICKNESS, on=web_frame)
s3d.join(base, lower_web, upper_web)
gusset_profile = s3d.poly([(-40, -3.75), (-40, 2.25), (-30, 2.25)])
gusset = s3d.extrude("Gusset", gusset_profile, BRACKET_THICKNESS)
s3d.join(base, gusset)
hole_frame = s3d.Frame((-8.75, 3.75, 30), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_CLEARANCE, on=hole_frame, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))