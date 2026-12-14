import sand3d as s3d

COVER_LENGTH = 100.0
COVER_WIDTH = 80.0
COVER_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
LATTICE_SPACING = 12.0
MARGIN = 10.0
CHAMFER_DIST = 6.0
RIB_WIDTH = 6.0
RIB_DEPTH = 2.0

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_DIST), COVER_THICKNESS)
hole_frames = s3d.grid(7, 6, LATTICE_SPACING, LATTICE_SPACING * 0.866, stagger=True).move(x=-4.0, y=-4.02)
s3d.hole(cover, HOLE_DIAMETER, on=hole_frames)
s3d.pocket(cover, s3d.rect(RIB_WIDTH, COVER_WIDTH + COVER_WIDTH), depth=RIB_DEPTH, on=cover.face("bottom"))
