import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 60.0
RIB_THICKNESS = 2.0

body = s3d.box("Enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
opening = s3d.at(s3d.extrude("Interior opening", s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS), OUTER_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(body, opening)
rib = s3d.at(s3d.box("Side rib", RIB_THICKNESS * 5, RIB_THICKNESS, OUTER_HEIGHT), y=OUTER_WIDTH / 2 + RIB_THICKNESS / 2)
s3d.join(body, rib)
hole_frames = s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=s3d.Frame((0, OUTER_WIDTH / 2 + RIB_THICKNESS, OUTER_HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=hole_frames)