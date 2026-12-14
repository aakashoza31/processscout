import sand3d as s3d

OUTER_DIAMETER = 60
INNER_DIAMETER = 30
RAIL_LENGTH = 80
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2
GROOVE_WIDTH = 8
GROOVE_DEPTH = 5
GROOVE_LENGTH = RAIL_LENGTH - 20
CHAMFER_SIZE = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 10

body = s3d.cylinder("Rail", OUTER_DIAMETER, RAIL_LENGTH)
s3d.hole(body, INNER_DIAMETER)
groove = s3d.box("groove tool", GROOVE_DEPTH + 2, GROOVE_WIDTH, GROOVE_LENGTH)
groove = s3d.at(groove, x=OUTER_DIAMETER / 2 - GROOVE_DEPTH / 2 + (GROOVE_DEPTH + 2) / 2, z=0)
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")
hole_radius = OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET
hole_frames = s3d.ring(4, hole_radius).move(z=RAIL_LENGTH / 2 - MOUNT_HOLE_OFFSET)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=hole_frames)
hole_frames = s3d.ring(4, hole_radius).move(z=-(RAIL_LENGTH / 2 - MOUNT_HOLE_OFFSET))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=hole_frames)