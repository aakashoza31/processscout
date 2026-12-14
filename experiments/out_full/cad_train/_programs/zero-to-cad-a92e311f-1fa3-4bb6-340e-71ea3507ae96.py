import sand3d as s3d

BASE_WIDTH = 80
BASE_HEIGHT = 30
BASE_THICKNESS = 5
BASE_MARGIN = 2
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 50
MOUNT_HOLE_OFFSET = 8
OUTER_DIAMETER = 30
INNER_DIAMETER = 28
SLEEVE_LENGTH = 60
END_FILLET = 0.2

base = s3d.box("ConduitSupport", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
sleeve = s3d.extrude("sleeve", s3d.circle(OUTER_DIAMETER), SLEEVE_LENGTH, on=base.face("top"))
s3d.hole(sleeve, INNER_DIAMETER)
s3d.soften(sleeve, END_FILLET, angle=30)
s3d.join(base, sleeve)
hole_y = BASE_HEIGHT / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, 2 * hole_y))