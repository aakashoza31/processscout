import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
ribs_x = s3d.extrude("rib_x", s3d.rect(PLATE_LENGTH, RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(ribs_x, CHAMFER_DISTANCE, edges="all")
ribs_x = s3d.at(ribs_x, z=PLATE_THICKNESS)
ribs_x = s3d.at(ribs_x, on=s3d.grid(1, 6, 0, RIB_SPACING))
ribs_y = s3d.extrude("rib_y", s3d.rect(RIB_WIDTH, PLATE_WIDTH), RIB_HEIGHT)
s3d.chamfer(ribs_y, CHAMFER_DISTANCE, edges="all")
ribs_y = s3d.at(ribs_y, z=PLATE_THICKNESS)
ribs_y = s3d.at(ribs_y, on=s3d.grid(7, 1, RIB_SPACING, 0))
s3d.join(base, ribs_x, ribs_y)
s3d.hole(base, HOLE_DIAMETER, depth=PLATE_THICKNESS + RIB_HEIGHT, on=[(-PLATE_LENGTH / 2 + HOLE_OFFSET, -PLATE_WIDTH / 2 + HOLE_OFFSET), (PLATE_LENGTH / 2 - HOLE_OFFSET, -PLATE_WIDTH / 2 + HOLE_OFFSET), (PLATE_LENGTH / 2 - HOLE_OFFSET, PLATE_WIDTH / 2 - HOLE_OFFSET), (-PLATE_LENGTH / 2 + HOLE_OFFSET, PLATE_WIDTH / 2 - HOLE_OFFSET)])
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS / 2, on=base.face("bottom"))