import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 5.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = LEAF_THICKNESS - 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_OFFSET = 5.0

plate = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, r=FILLET_RADIUS), LEAF_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-LEAF_LENGTH / 2 + MOUNT_OFFSET, 0), (LEAF_LENGTH / 2 - MOUNT_OFFSET, 0)])
rib_frames = [s3d.Frame((x, 0, LEAF_THICKNESS)) for x in (-35.0, -20.0, -5.0, 10.0, 25.0)]
ribs = s3d.at(s3d.box("TopRib", RIB_WIDTH, LEAF_WIDTH, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)