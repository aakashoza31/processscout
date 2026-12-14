import sand3d as s3d

COVER_OUTER_RADIUS = 40
WALL_THICKNESS = 5
COVER_INNER_RADIUS = COVER_OUTER_RADIUS - WALL_THICKNESS
COVER_HEIGHT = 30
SEAL_GROOVE_WIDTH = 2
SEAL_GROOVE_DEPTH = 1.5
HOLE_DIAMETER = 4
HOLE_COUNT = 6
HOLE_RADIUS = COVER_OUTER_RADIUS - WALL_THICKNESS / 2
RIB_THICKNESS = 2
RIB_WIDTH = 20
RIB_HEIGHT = COVER_HEIGHT * 0.5

RING_HEIGHT = COVER_HEIGHT - SEAL_GROOVE_WIDTH
cover = s3d.tube("cover", COVER_OUTER_RADIUS * 2, COVER_INNER_RADIUS * 2, RING_HEIGHT)
s3d.at(cover, z=0)
# The source cuts a shallow circular recess into the bottom face of the annulus.
groove = s3d.cylinder("seal groove tool", (COVER_OUTER_RADIUS - SEAL_GROOVE_DEPTH) * 2, SEAL_GROOVE_DEPTH)
s3d.cut(cover, groove)
s3d.hole(cover, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS).move(z=RING_HEIGHT))
# One rectangular radial rib occupies the -Y side of the bore.
rib = s3d.at(s3d.box("internal rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=COVER_INNER_RADIUS + RIB_THICKNESS / 2, y=-RIB_WIDTH / 2, z=COVER_HEIGHT * 0.25)
s3d.join(cover, rib)