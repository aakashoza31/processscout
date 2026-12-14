import sand3d as s3d

PLATE_OUTER_DIA = 60
PLATE_THICKNESS = 5
HOLE_DIA = 9
HOLE_DEPTH = 3
POCKET_OUTER_DIA = 50
POCKET_INNER_DIA = HOLE_DIA + 10
POCKET_DEPTH = 2
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_PITCH = 40
RIB_THICKNESS = 2
RIB_HEIGHT = 1.5
NOTCH_WIDTH = 4
NOTCH_DEPTH = 1
RIB_LENGTH = PLATE_OUTER_DIA / 2 - 5

plate = s3d.cylinder("plate", PLATE_OUTER_DIA, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, depth=HOLE_DEPTH, on=(0, 0, PLATE_THICKNESS))
pocket = s3d.tube("underside pocket cutter", POCKET_OUTER_DIA, POCKET_INNER_DIA, POCKET_DEPTH)
s3d.cut(plate, pocket)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_PITCH / 2))
rib = s3d.extrude("radial rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), RIB_HEIGHT)
ribs = s3d.at(rib, z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(4, 0))
s3d.join(plate, ribs)
notch = s3d.box("rim notch cutter", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + POCKET_DEPTH + RIB_HEIGHT)
notch = s3d.at(notch, x=PLATE_OUTER_DIA / 2 - NOTCH_DEPTH / 2, z=PLATE_THICKNESS / 2 - (PLATE_THICKNESS + POCKET_DEPTH + RIB_HEIGHT) / 2)
s3d.cut(plate, notch)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)