import sand3d as s3d
MATERIAL_THICKNESS = 4
LEG_LENGTH = 50
LEG_WIDTH = 10
TAB_LENGTH = 15
TAB_WIDTH = 10
CHAMFER_SIZE = 1
TAP_DIAMETER = 4
TAP_DEPTH = 3
SLOT_WIDTH = 2
SLOT_HEIGHT = 5
SLOT_SPACING = 12
SLOT_COUNT = 2
horizontal = s3d.box("Horizontal leg", LEG_LENGTH, LEG_WIDTH, MATERIAL_THICKNESS)
vertical = s3d.at(s3d.box("Vertical leg", LEG_WIDTH, LEG_LENGTH, MATERIAL_THICKNESS), z=MATERIAL_THICKNESS)
s3d.join(horizontal, vertical)
s3d.chamfer(horizontal, CHAMFER_SIZE, edges="side")