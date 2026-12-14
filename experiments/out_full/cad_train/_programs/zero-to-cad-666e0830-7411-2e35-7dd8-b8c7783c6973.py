import sand3d as s3d

PLATE_WIDTH = 90
PLATE_HEIGHT = 70
PLATE_THICKNESS = 5
MOUNT_HOLE_DIAMETER = 10
EDGE_CHAMFER = 0.8
SLOT_LENGTH = 60
SLOT_WIDTH = 3
SLOT_ANGLE = 45
RADIAL_HOLE_RADIUS = 4
RADIAL_HOLE_COUNT = 8
RADIAL_HOLE_RADIUS_FROM_CENTER = 25
RIB_THICKNESS = 2
RIB_WIDTH = 12
RIB_SPACING = 15
SLOT_SPACING_X = PLATE_WIDTH * 0.4
SLOT_SPACING_Y = PLATE_HEIGHT * 0.4

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", MOUNT_HOLE_DIAMETER, PLATE_THICKNESS / 2), z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_tool = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2), z=PLATE_THICKNESS / 2, rz=SLOT_ANGLE)
s3d.cut(plate, slot_tool)
grid_slots = s3d.at(s3d.extrude("grid slots", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3), z=PLATE_THICKNESS / 2, rz=SLOT_ANGLE, on=s3d.grid(2, 2, SLOT_SPACING_X, SLOT_SPACING_Y))
s3d.cut(plate, grid_slots)
s3d.hole(plate, RADIAL_HOLE_RADIUS, on=s3d.ring(RADIAL_HOLE_COUNT, RADIAL_HOLE_RADIUS_FROM_CENTER))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_HEIGHT - 2 * EDGE_CHAMFER, RIB_THICKNESS), x=-PLATE_WIDTH / 2 + RIB_SPACING, z=PLATE_THICKNESS - RIB_THICKNESS)
rib_center = s3d.at(s3d.copy(ribs), x=0)
rib_other = s3d.at(s3d.copy(ribs), x=PLATE_WIDTH / 2 - RIB_SPACING)
s3d.join(plate, ribs, rib_center, rib_other)