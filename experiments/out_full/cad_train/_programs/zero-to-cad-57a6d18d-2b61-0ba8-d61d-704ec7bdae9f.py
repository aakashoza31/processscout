import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
VERTICAL_LEG_HEIGHT = 40.0
HORIZONTAL_LEG_LENGTH = 40.0
GUSSET_THICKNESS = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 1.0

horiz_offset_x = -PLATE_WIDTH / 2 + PLATE_THICKNESS / 2
horiz_offset_z = -VERTICAL_LEG_HEIGHT / 2 - PLATE_WIDTH / 2
vertical = s3d.at(s3d.box("Vertical leg", PLATE_WIDTH, PLATE_THICKNESS, VERTICAL_LEG_HEIGHT), z=60.0)
horizontal = s3d.at(s3d.box("Horizontal leg", PLATE_THICKNESS, HORIZONTAL_LEG_LENGTH, PLATE_WIDTH), x=horiz_offset_x, z=0.0)
gusset_offset_z = horiz_offset_z + PLATE_WIDTH / 2
gusset = s3d.at(s3d.box("Gusset", GUSSET_THICKNESS, PLATE_THICKNESS, PLATE_WIDTH), x=horiz_offset_x, z=30.0)
s3d.join(vertical, horizontal, gusset)
s3d.chamfer(vertical, CHAMFER_SIZE, edges="top")