import sand3d as s3d

PLATE_WIDTH = 25.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 5.0
BRACKET_THICKNESS = 4.0
BRACKET_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 5.5
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0
GUSSET_THICKNESS = 3.0
GUSSET_HEIGHT = 12.0

base = s3d.at(s3d.box("bracket", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), y=-2)
bracket_center_y = PLATE_LENGTH / 2 + BRACKET_THICKNESS / 2 - 2
upright = s3d.at(s3d.box("upright", PLATE_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT), y=bracket_center_y, z=0)
rib_center_z = PLATE_THICKNESS / 2 + RIB_HEIGHT / 2
rib_x = PLATE_WIDTH / 2 - RIB_SPACING
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), x=-rib_x, y=-2, z=PLATE_THICKNESS)
rib_right = s3d.at(s3d.box("rib right", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), x=rib_x, y=-2, z=PLATE_THICKNESS)
rib_outer_x = rib_x + RIB_WIDTH / 2
gusset = s3d.at(s3d.box("gusset", GUSSET_THICKNESS, GUSSET_THICKNESS, GUSSET_HEIGHT), x=rib_outer_x + GUSSET_THICKNESS / 2, y=-2, z=0.5)
s3d.join(base, upright, ribs, rib_right, gusset)
bracket_outer_y = 32
hole_center_z = 7.5
s3d.hole(base, HOLE_CLEARANCE, on=s3d.Frame((0, bracket_outer_y, hole_center_z), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)