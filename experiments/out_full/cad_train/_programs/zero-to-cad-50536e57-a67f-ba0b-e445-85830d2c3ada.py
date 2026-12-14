import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_OCTAGON_DIAMETER = 40.0
THICKNESS = 5.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

part = s3d.extrude("Part", s3d.circle(OUTER_DIAMETER), THICKNESS)
# Vertices of a regular octagon on the 20 mm radius, in the XY plane.
OCTAGON_VERTICES = [(20, 0), (14.14, 14.14), (0, 20), (-14.14, 14.14), (-20, 0), (-14.14, -14.14), (0, -20), (14.14, -14.14)]
opening = s3d.poly(OCTAGON_VERTICES, chamfer=CHAMFER_DIST)
part = s3d.cut(part, s3d.extrude("Octagon cutter", opening, THICKNESS))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0), (0, MOUNT_HOLE_OFFSET), (0, -MOUNT_HOLE_OFFSET)])