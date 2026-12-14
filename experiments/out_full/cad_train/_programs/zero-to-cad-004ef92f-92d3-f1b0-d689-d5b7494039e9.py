import sand3d as s3d
OVERALL_SIZE = 80.0
THICKNESS = 5.0
MARGIN = 8.0
SLOT_SIDE = 6.0
SLOT_PITCH = 15.0
CENTRAL_BOSS_DIA = 20.0
CENTRAL_BOSS_HEIGHT = 2.0
EDGE_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 6.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 4.0

plate = s3d.extrude("base_plate", s3d.rect(OVERALL_SIZE, OVERALL_SIZE, r=EDGE_FILLET_RADIUS), THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
horizontal_rib = s3d.at(s3d.box("horizontal_rib", OVERALL_SIZE - 2 * MARGIN, RIB_THICKNESS, RIB_HEIGHT), z=0)
vertical_rib = s3d.at(s3d.box("vertical_rib", RIB_THICKNESS, OVERALL_SIZE - 2 * MARGIN, RIB_HEIGHT), z=0)
s3d.join(plate, horizontal_rib, vertical_rib)
boss = s3d.at(s3d.cylinder("central_boss", CENTRAL_BOSS_DIA, CENTRAL_BOSS_HEIGHT), z=RIB_HEIGHT + THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, MOUNT_HOLE_DIA, depth=THICKNESS, on=s3d.grid(2, 2, OVERALL_SIZE - 2 * MOUNT_HOLE_OFFSET, OVERALL_SIZE - 2 * MOUNT_HOLE_OFFSET).move(z=RIB_HEIGHT))
vents = s3d.extrude("triangular_vent", s3d.polygon(3, 2 * SLOT_SIDE), THICKNESS)
vents = s3d.at(vents, z=RIB_HEIGHT, on=s3d.grid(5, 5, SLOT_PITCH, SLOT_PITCH).move(x=-2, y=-2))
s3d.cut(plate, vents)