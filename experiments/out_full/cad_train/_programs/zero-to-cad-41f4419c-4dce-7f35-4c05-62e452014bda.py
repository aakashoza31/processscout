import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 40.0
MATERIAL_THICKNESS = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_EDGE_CLEARANCE = 6.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 8.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 1.0

plate = s3d.box("base", OVERALL_LENGTH, OVERALL_WIDTH, MATERIAL_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, OVERALL_LENGTH - 2 * MOUNT_EDGE_CLEARANCE, OVERALL_WIDTH - 2 * MOUNT_EDGE_CLEARANCE))
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), MATERIAL_THICKNESS + 2 * CHAMFER_DISTANCE)
slot = s3d.at(slot, x=OVERALL_LENGTH / 2 - SLOT_LENGTH / 2, z=-CHAMFER_DISTANCE)
s3d.cut(plate, slot)

boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=MATERIAL_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="top bottom")
s3d.join(plate, boss)

def rib_at(x, y):
    rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
    s3d.fillet(rib, FILLET_RADIUS)
    return s3d.at(rib, x=x, y=y, z=MATERIAL_THICKNESS)

rib_x = OVERALL_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib_y = OVERALL_WIDTH / 2 - RIB_OFFSET - RIB_HEIGHT / 2
s3d.join(plate, rib_at(rib_x, 0), rib_at(-rib_x, 0), rib_at(0, rib_y), rib_at(0, -rib_y))