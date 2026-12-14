import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 50.0
COVER_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 3.0
HOLE_MARGIN = 8.0
HOLE_PITCH_X = 12.0
HOLE_PITCH_Y = 12.0
FILLET_RADIUS = 1.0

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, r=FILLET_RADIUS), COVER_THICKNESS)
cover = s3d.at(cover, z=COVER_THICKNESS / 2 - RIB_HEIGHT / 2)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, COVER_WIDTH - 2 * RIB_SPACING, r=FILLET_RADIUS), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(int((COVER_LENGTH - 2 * RIB_SPACING) // RIB_SPACING) + 1, 1, RIB_SPACING))
s3d.join(cover, ribs)
num_holes_x = int((COVER_LENGTH - 2 * HOLE_MARGIN) // HOLE_PITCH_X) + 1
num_holes_y = int((COVER_WIDTH - 2 * HOLE_MARGIN) // HOLE_PITCH_Y) + 1
holes = s3d.grid(num_holes_x, num_holes_y, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=-COVER_LENGTH / 2 + HOLE_MARGIN + (num_holes_x - 1) * HOLE_PITCH_X / 2, y=-COVER_WIDTH / 2 + HOLE_MARGIN + (num_holes_y - 1) * HOLE_PITCH_Y / 2)
s3d.hole(cover, HOLE_DIAMETER, on=holes)