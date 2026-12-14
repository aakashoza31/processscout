import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 40.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0

half_length = PLATE_LENGTH / 2
half_width = PLATE_WIDTH / 2
corner = CHAMFER_DISTANCE
plate_profile = s3d.poly([(-half_length + corner, -half_width), (half_length - corner, -half_width), (half_length, -half_width + corner), (half_length, half_width - corner), (half_length - corner, half_width), (-half_length + corner, half_width), (-half_length, half_width - corner), (-half_length, -half_width + corner)])
plate = s3d.at(s3d.extrude("plate", plate_profile, PLATE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
rib_x = s3d.at(s3d.box("horizontal rib", PLATE_LENGTH - 20, RIB_WIDTH, RIB_HEIGHT), z=0)
rib_y = s3d.at(s3d.box("vertical rib", RIB_WIDTH, PLATE_WIDTH - 20, RIB_HEIGHT), z=0)
s3d.join(plate, boss, rib_x, rib_y)
# The five lattice holes are the centre and the two symmetric pairs at one spacing and half-row offset.
row_offset = HOLE_SPACING * math.sqrt(3) / 2
lattice_holes = [(-HOLE_SPACING, -row_offset), (0, -row_offset), (HOLE_SPACING, -row_offset), (-HOLE_SPACING, row_offset), (0, row_offset), (HOLE_SPACING, row_offset)]
s3d.hole(plate, HOLE_DIAMETER, on=lattice_holes)
mount_pitch = PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, mount_pitch, mount_pitch))