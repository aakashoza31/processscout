import sand3d as s3d

OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
OVERALL_LENGTH = 100.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_SPACING_ANGLE = 30.0
MOUNT_HOLE_DIAMETER = 5.0

body = s3d.cylinder("outer body", OUTER_DIAMETER, OVERALL_LENGTH)
s3d.hole(body, OUTER_DIAMETER - 2 * WALL_THICKNESS, depth=OVERALL_LENGTH - 2 * WALL_THICKNESS, on=(0, 0, WALL_THICKNESS))
ribs = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH), OVERALL_LENGTH)
rib_frames = s3d.ring(12, OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - 0.2)
ribs = s3d.at(ribs, on=rib_frames)
s3d.join(body, ribs)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=OVERALL_LENGTH + 2 * WALL_THICKNESS)