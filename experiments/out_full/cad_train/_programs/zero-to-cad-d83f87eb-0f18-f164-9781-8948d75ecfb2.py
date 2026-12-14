import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CHAMFER_DISTANCE = 1.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 2.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 10.0
VENT_ROWS = 2
VENT_COLS = 4
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 5.0

outer = s3d.extrude("enclosure", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_HEIGHT)
cavity = s3d.at(s3d.box("cavity", BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, BASE_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(outer, cavity)

# The four positions on each long side are two heights by two Y offsets.
side_holes = [s3d.Frame((x, y, z), normal=(1, 0, 0))
              for x in (-BASE_LENGTH / 2, BASE_LENGTH / 2)
              for y in (-BASE_WIDTH / 2 + MOUNT_HOLE_OFFSET, BASE_WIDTH / 2 - MOUNT_HOLE_OFFSET)
              for z in (MOUNT_HOLE_OFFSET, BASE_HEIGHT - MOUNT_HOLE_OFFSET)]
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * WALL_THICKNESS, on=side_holes)

rib = s3d.at(s3d.box("rib", BASE_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS, WALL_THICKNESS), y=-BASE_WIDTH / 2 + WALL_THICKNESS + WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.join(outer, rib)