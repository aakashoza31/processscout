import sand3d as s3d

GEAR_DIAMETER = 80.0
GEAR_WIDTH = 20.0
NUM_TEETH = 12
TOOTH_DEPTH = 8.0
TOOTH_THICKNESS = 6.0
BORE_DIAMETER = 20.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
TAB_LENGTH = 30.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 5.0
POCKET_LENGTH = 25.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 5.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 15.0

outer_radius = GEAR_DIAMETER / 2
gear = s3d.cylinder("Gear", GEAR_DIAMETER, GEAR_WIDTH)
s3d.hole(gear, BORE_DIAMETER)
tab = s3d.at(s3d.box("Mounting tab", TAB_LENGTH, TAB_WIDTH * 2, TAB_THICKNESS), x=outer_radius - TAB_THICKNESS / 2, z=(GEAR_WIDTH - TAB_THICKNESS) / 2)
s3d.chamfer(tab, CHAMFER_DISTANCE)
s3d.join(gear, tab)
pocket_tool = s3d.at(s3d.box("Opposite pocket", POCKET_LENGTH, POCKET_WIDTH * 2, POCKET_DEPTH), x=-(outer_radius - POCKET_DEPTH / 2), z=(GEAR_WIDTH - POCKET_DEPTH) / 2)
s3d.cut(gear, pocket_tool)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, GEAR_WIDTH), x=RIB_OFFSET)
s3d.join(gear, rib)