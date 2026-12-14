import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 4.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
CLEARANCE_HOLE_DIAMETER = 4.5
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 2.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), z=PLATE_THICKNESS / 2)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
rib_center_x = -PLATE_WIDTH / 2 + RIB_SPACING
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_HEIGHT, RIB_THICKNESS), x=rib_center_x)
s3d.join(plate, rib)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET_X * 2, HOLE_OFFSET_Y * 2))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="plate.side")