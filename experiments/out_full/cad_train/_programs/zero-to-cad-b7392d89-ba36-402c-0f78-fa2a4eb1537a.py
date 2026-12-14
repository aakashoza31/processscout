import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = SLOT_LENGTH / 2 + 12.0
HOLE_SPACING = 12.0
RIB_WIDTH = 8.0
RIB_EXTRA_THICKNESS = 2.0
RIB_OFFSET_Y = 15.0
COUNTERBORE_DIA = 8.0
COUNTERBORE_DEPTH = 2.0
CHAMFER_DIST = 0.6
base = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(base, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS)
left_holes = s3d.grid(1, 3, 0, HOLE_SPACING).move(x=-HOLE_OFFSET_X)
right_holes = s3d.grid(1, 3, 0, HOLE_SPACING).move(x=HOLE_OFFSET_X)
s3d.hole(base, HOLE_DIAMETER, on=left_holes, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.hole(base, HOLE_DIAMETER, on=right_holes, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
rib = s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * CORNER_RADIUS, chamfer=CHAMFER_DIST), RIB_EXTRA_THICKNESS)
rib = s3d.at(rib, y=RIB_OFFSET_Y, z=PLATE_THICKNESS / 2)
rib2 = s3d.at(s3d.copy(rib), y=-RIB_OFFSET_Y)
cross = s3d.extrude("Cross rib", s3d.rect(PLATE_LENGTH - 2 * CORNER_RADIUS, RIB_WIDTH, chamfer=CHAMFER_DIST), RIB_EXTRA_THICKNESS)
cross = s3d.at(cross, z=PLATE_THICKNESS / 2)
s3d.join(base, rib, rib2, cross)