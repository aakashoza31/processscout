import sand3d as s3d
OUTER_DIAMETER = 60.0
INNER_DIAMETER = 20.0
THICKNESS = 15.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 4.0
SET_SCREW_HOLE_DIA = 5.0
SET_SCREW_OFFSET = 20.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 24.0
POCKET_RADIUS = 15.0
POCKET_CENTER_X = 12.5
POCKET_CENTER_Y = 7.5
ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
groove = s3d.extrude("groove tool", s3d.circle(OUTER_DIAMETER - 2 * GROOVE_DEPTH), GROOVE_WIDTH + 1)
groove = s3d.at(groove, z=THICKNESS - GROOVE_WIDTH)
s3d.cut(ring, groove)
s3d.hole(ring, SET_SCREW_HOLE_DIA, on=(SET_SCREW_OFFSET, 0))
s3d.hole(ring, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
pocket = s3d.extrude("weight pocket tool", s3d.circle(POCKET_RADIUS), THICKNESS / 2)
pocket = s3d.at(pocket, x=POCKET_CENTER_X, y=POCKET_CENTER_Y)
s3d.cut(ring, pocket)