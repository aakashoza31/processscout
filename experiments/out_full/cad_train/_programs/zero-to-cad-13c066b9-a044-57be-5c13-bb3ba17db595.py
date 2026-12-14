import sand3d as s3d

HUB_DIAMETER = 30.0
HUB_WIDTH = 15.0
FLANGE_OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_SETBACK = 4.0
NUMBER_OF_RIBS = 6
PILOT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_OFFSET = 8.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 8.0
SET_SCREW_DEPTH = 12.0
CHAMFER_AMOUNT = 0.8

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_WIDTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_THICKNESS), z=HUB_WIDTH)
s3d.join(hub, flange)
rib_radius = FLANGE_OUTER_DIAMETER / 2 - RIB_SETBACK
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=[s3d.Frame((rib_radius, 0, HUB_WIDTH + FLANGE_THICKNESS)), s3d.Frame((rib_radius / 2, rib_radius * 0.866, HUB_WIDTH + FLANGE_THICKNESS)), s3d.Frame((-rib_radius / 2, rib_radius * 0.866, HUB_WIDTH + FLANGE_THICKNESS)), s3d.Frame((-rib_radius, 0, HUB_WIDTH + FLANGE_THICKNESS)), s3d.Frame((-rib_radius / 2, -rib_radius * 0.866, HUB_WIDTH + FLANGE_THICKNESS)), s3d.Frame((rib_radius / 2, -rib_radius * 0.866, HUB_WIDTH + FLANGE_THICKNESS))])
s3d.join(hub, ribs)
s3d.hole(hub, PILOT_HOLE_DIAMETER)
mount_hole_radius = FLANGE_OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, mount_hole_radius))
side_frame = s3d.Frame((0, FLANGE_OUTER_DIAMETER / 2, HUB_WIDTH + FLANGE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(hub, SET_SCREW_DIAMETER, depth=FLANGE_OUTER_DIAMETER + HUB_WIDTH + FLANGE_THICKNESS + RIB_HEIGHT, on=side_frame, cbore=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_DEPTH))
s3d.chamfer(hub, CHAMFER_AMOUNT, angle=30)