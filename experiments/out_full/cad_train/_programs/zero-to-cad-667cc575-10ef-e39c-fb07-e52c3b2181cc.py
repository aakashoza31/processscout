import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 50
PLATE_THICKNESS = 8
CORNER_FILLET = 5
HOLE_DIAMETER = 12
RIB_SPACING = 12
RIB_WIDTH = 6
RIB_THICKNESS = 3
RIB_CHAMFER = 0.5

rib_length = PLATE_LENGTH - 2 * CORNER_FILLET
rib_count = int((PLATE_WIDTH - 2 * CORNER_FILLET) // RIB_SPACING)
base = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET), PLATE_THICKNESS)
rib_frames = s3d.grid(1, rib_count, 0, RIB_SPACING).move(y=-2)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(rib_length, RIB_WIDTH, chamfer=RIB_CHAMFER), RIB_THICKNESS), on=rib_frames, z=PLATE_THICKNESS)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER)