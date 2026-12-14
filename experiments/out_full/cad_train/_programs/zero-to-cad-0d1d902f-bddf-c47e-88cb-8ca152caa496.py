import sand3d as s3d

PIPE_OUTER_RADIUS = 10
PIPE_WALL_THICKNESS = 2
PIPE_INNER_RADIUS = PIPE_OUTER_RADIUS - PIPE_WALL_THICKNESS
PIPE_LENGTH = 40
FLANGE_RADIUS = 20
FLANGE_THICKNESS = 5
MOUNT_HOLE_RADIUS = 3
MOUNT_HOLE_SPACING = 30

outer_x = s3d.at(s3d.tube("outer_x", PIPE_OUTER_RADIUS * 2, PIPE_INNER_RADIUS * 2, PIPE_LENGTH), x=-PIPE_LENGTH, ry=90)
outer_y = s3d.at(s3d.tube("outer_y", PIPE_OUTER_RADIUS * 2, PIPE_INNER_RADIUS * 2, PIPE_LENGTH), rx=90)
s3d.join(outer_x, outer_y)
flange_x = s3d.at(s3d.cylinder("flange_x", FLANGE_RADIUS * 2, FLANGE_THICKNESS), x=-PIPE_LENGTH-FLANGE_THICKNESS, ry=90)
flange_y = s3d.at(s3d.cylinder("flange_y", FLANGE_RADIUS * 2, FLANGE_THICKNESS), y=-PIPE_LENGTH, rx=90)
s3d.join(outer_x, flange_x, flange_y)
s3d.hole(outer_x, PIPE_INNER_RADIUS * 2, on=s3d.Frame(origin=(-PIPE_LENGTH, 0, 0), normal=(1, 0, 0)))
s3d.hole(outer_x, PIPE_INNER_RADIUS * 2, on=s3d.Frame(origin=(0, -PIPE_LENGTH, 0), normal=(0, -1, 0)))
s3d.hole(outer_x, MOUNT_HOLE_RADIUS * 2, depth=FLANGE_THICKNESS * 2, on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING, on=s3d.Frame(origin=(-PIPE_LENGTH-FLANGE_THICKNESS, -MOUNT_HOLE_SPACING/2, 0), normal=(1, 0, 0))) )
s3d.hole(outer_x, MOUNT_HOLE_RADIUS * 2, depth=FLANGE_THICKNESS * 2, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, 0, on=s3d.Frame(origin=(0, -PIPE_LENGTH-FLANGE_THICKNESS-FLANGE_THICKNESS*2, 0), normal=(0, -1, 0))) )
s3d.transform(outer_x, x=PIPE_LENGTH/2+FLANGE_THICKNESS/2, y=PIPE_LENGTH/2+FLANGE_THICKNESS/2, z=PIPE_OUTER_RADIUS)
