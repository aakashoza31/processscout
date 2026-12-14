import sand3d as s3d

CONDUIT_BASE_WIDTH = 80.0
CONDUIT_HEIGHT = 40.0
CONDUIT_LENGTH = 100.0
WALL_THICKNESS = 1.0
DRAFT_ANGLE = 5.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 3

outer_profile = s3d.poly([(-CONDUIT_BASE_WIDTH / 2, -CONDUIT_HEIGHT / 2), (CONDUIT_BASE_WIDTH / 2, -CONDUIT_HEIGHT / 2), (0, CONDUIT_HEIGHT / 2)])
outer = s3d.extrude("conduit", outer_profile, CONDUIT_LENGTH, taper=DRAFT_ANGLE)
inner_profile = s3d.offset(outer_profile, -WALL_THICKNESS)
inner = s3d.extrude("inner", inner_profile, CONDUIT_LENGTH - 2 * WALL_THICKNESS, taper=DRAFT_ANGLE)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
sloping_face = s3d.Frame((CONDUIT_BASE_WIDTH / 4, 0, 0), normal=(1, 1, 0), up=(0, 0, 1))
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, CONDUIT_LENGTH / (HOLE_COUNT - 1), on=sloping_face))
