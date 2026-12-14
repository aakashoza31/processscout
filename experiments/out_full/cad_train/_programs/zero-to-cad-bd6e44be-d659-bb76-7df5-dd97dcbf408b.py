import sand3d as s3d

OUTER_DIAM = 80
BODY_HEIGHT = 30
FLANGE_DIAM = 100
FLANGE_THICKNESS = 10
INNER_DIAM = 40
TOOTH_DEPTH = 5
TOOTH_WIDTH = 6
TOOTH_COUNT = 12
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_OFFSET = 38
CHAMFER_DIST = 2

base = s3d.cylinder("base", OUTER_DIAM, BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIAM, FLANGE_THICKNESS), z=BODY_HEIGHT)
s3d.join(base, flange)
s3d.hole(base, INNER_DIAM, depth=BODY_HEIGHT + FLANGE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIA, depth=BODY_HEIGHT + FLANGE_THICKNESS, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=0, angle=360).turn(rz=0))
tooth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_DEPTH, BODY_HEIGHT), y=22, z=0)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0, angle=360))
s3d.join(base, teeth)
s3d.chamfer(base, CHAMFER_DIST, edges="side")