import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 4.0
POCKET_FILLET_RADIUS = 2.0
CLEARANCE_HOLE_DIAMETER = 2.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_HEIGHT = 1.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
RETAINER_WALL_THICKNESS = 2.0
RETAINER_DEPTH = PLATE_THICKNESS - POCKET_DEPTH - 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
pocket = s3d.cylinder("Pocket", POCKET_DIAMETER, POCKET_DEPTH)
plate = s3d.cut(plate, pocket)
retainer_width = POCKET_DIAMETER + 2 * RETAINER_WALL_THICKNESS
retainer = s3d.at(s3d.box("Retainer", retainer_width, retainer_width, RETAINER_DEPTH), z=POCKET_DEPTH)
plate = s3d.join(plate, retainer)
cutter_depth = PLATE_THICKNESS + RIB_HEIGHT + 2 * POCKET_DEPTH
plate = s3d.hole(plate, CLEARANCE_HOLE_DIAMETER)
mount_frames = s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y)
plate = s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH - 2 * CORNER_RADIUS, RIB_HEIGHT), on=s3d.grid(4, 1, 2 * (PLATE_LENGTH / 2 - RIB_SPACING) / 3), z=PLATE_THICKNESS)
plate = s3d.join(plate, ribs)