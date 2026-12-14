import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
COVER_THICKNESS = 10.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
LIP_HEIGHT = 3.0
LIP_CHAMFER = 0.8
THREAD_DIAMETER = 6.0
THREAD_LENGTH = 8.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 4.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mount_hole_distance = outer_radius - WALL_THICKNESS / 2
cover_radius = outer_radius - GROOVE_WIDTH / 2
lip_outer_radius = outer_radius + LIP_HEIGHT
lip_bottom = COVER_THICKNESS - LIP_HEIGHT / 2
clearance = WALL_THICKNESS / 10

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), COVER_THICKNESS)
s3d.hole(base, 2 * inner_radius, depth=COVER_THICKNESS)
cover = s3d.at(s3d.cylinder("cover", 2 * cover_radius, GROOVE_DEPTH), z=COVER_THICKNESS - GROOVE_DEPTH)
s3d.join(base, cover)
lip = s3d.extrude("lip", s3d.circle(2 * lip_outer_radius), LIP_HEIGHT)
s3d.hole(lip, 2 * outer_radius, depth=LIP_HEIGHT + 2 * clearance)
lip = s3d.at(lip, z=lip_bottom)
s3d.chamfer(lip, LIP_CHAMFER, edges=["lip.top", "lip.bottom"], angle=15)
s3d.join(base, lip)
s3d.hole(base, THREAD_DIAMETER, on=(0, 0, COVER_THICKNESS - GROOVE_DEPTH), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, mount_hole_distance))