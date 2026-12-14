import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 40.0
CLIP_THICKNESS = 5.0
OPENING_WIDTH = 45.0
OPENING_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 15.0

plate = s3d.extrude("Clip", s3d.rect(CLIP_LENGTH, CLIP_WIDTH), CLIP_THICKNESS)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=CLIP_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(CLIP_LENGTH, CLIP_WIDTH), RIB_HEIGHT, on=plate.face("top"))
rib_inner = s3d.extrude("Rib opening", s3d.rect(CLIP_LENGTH - 2 * RIB_THICKNESS, CLIP_WIDTH - 2 * RIB_THICKNESS), RIB_HEIGHT)
s3d.cut(rib, s3d.at(rib_inner, z=CLIP_THICKNESS))
s3d.join(plate, rib)
s3d.soften(plate, FILLET_RADIUS, angle=89)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(5, 1, MOUNT_HOLE_SPACING).move(x=-30.5))