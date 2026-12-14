import sand3d as s3d
OVERALL_CROSS_LENGTH = 80.0
CROSS_WIDTH = 40.0
THICKNESS = 10.0
BOSS_SIDE = 20.0
BOSS_HEIGHT = 8.0
SNAP_PIN_DIAMETER = 5.0
SNAP_PIN_HEIGHT = 6.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
POCKET_DEPTH = 4.0
JOIN_OVERLAP = 0.01

base = s3d.extrude("cross plate", s3d.rect(CROSS_WIDTH, OVERALL_CROSS_LENGTH), THICKNESS)
base = s3d.at(base, z=RIB_HEIGHT)
horizontal_arm = s3d.extrude("horizontal arm", s3d.rect(OVERALL_CROSS_LENGTH, CROSS_WIDTH), THICKNESS)
horizontal_arm = s3d.at(horizontal_arm, z=RIB_HEIGHT)
s3d.join(base, horizontal_arm)
rib_length = CROSS_WIDTH / 2 - RIB_THICKNESS
rib = s3d.box("underside rib", RIB_THICKNESS, rib_length, RIB_HEIGHT + JOIN_OVERLAP)
rib = s3d.at(rib, z=0)
ribs = s3d.at(s3d.copy(rib), on=s3d.grid(2, 1, OVERALL_CROSS_LENGTH / 2))
side_rib = s3d.transform(s3d.copy(rib), rz=90)
side_ribs = s3d.at(side_rib, on=s3d.grid(2, 1, OVERALL_CROSS_LENGTH / 2))
s3d.delete(rib)
s3d.join(base, ribs, side_ribs)
offset = OVERALL_CROSS_LENGTH / 2 - SNAP_PIN_DIAMETER
pins = s3d.at(s3d.cylinder("snap pin", SNAP_PIN_DIAMETER, SNAP_PIN_HEIGHT + JOIN_OVERLAP), z=THICKNESS + RIB_HEIGHT - JOIN_OVERLAP, on=s3d.ring(4, offset))
s3d.join(base, pins)