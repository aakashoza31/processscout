import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
PLATE_DRAFT_ANGLE = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
VENT_DIA = 12.0
VENT_SPACING_X = 20.0
VENT_SPACING_Y = 20.0
VENT_ROWS = 3
VENT_COLS = 4
VENT_FILLET_RADIUS = 1.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 6.0

rib_overlap = PLATE_THICKNESS * 0.001
rib_height_actual = RIB_HEIGHT + rib_overlap
base_z = RIB_HEIGHT - rib_overlap
base = s3d.at(s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS, taper=-PLATE_DRAFT_ANGLE), z=base_z)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=base_z + PLATE_THICKNESS)
s3d.join(base, boss)

rib_length_y = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
rib_length_x = PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET
rib_count_x = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING)
rib_count_y = int((PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING)
vertical_rib = s3d.box("VerticalRib", RIB_THICKNESS, rib_length_y, rib_height_actual)
horizontal_rib = s3d.box("HorizontalRib", rib_length_x, RIB_THICKNESS, rib_height_actual)
verticals = s3d.at(vertical_rib, on=s3d.grid(rib_count_x - 1, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=0)
horizontals = s3d.at(horizontal_rib, on=s3d.grid(1, rib_count_y - 1, 0, RIB_SPACING), z=0)
s3d.join(base, verticals, horizontals)

mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
mount_frames = [s3d.Frame((mount_x, mount_y, base_z)), s3d.Frame((-mount_x, mount_y, base_z)), s3d.Frame((-mount_x, -mount_y, base_z)), s3d.Frame((mount_x, -mount_y, base_z))]
s3d.hole(base, MOUNT_HOLE_DIA, on=mount_frames)
vents = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(z=base_z)
s3d.hole(base, VENT_DIA, on=vents)