import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 4.0
RIB_LENGTH = PLATE_LENGTH - 20.0
CLEARANCE_DIAMETER = 8.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 4.0
REINF_THICKNESS = 2.0
REINF_GAP = 3.0

rib_center_y = -PLATE_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
reinforcement_length = PLATE_LENGTH - 2 * REINF_GAP
rib_pocket_width = RIB_WIDTH / 2
rib_pocket_depth = RIB_HEIGHT / 4
origin_lift = PLATE_THICKNESS / 2

base = s3d.at(s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS), z=origin_lift)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, r=FILLET_RADIUS), RIB_HEIGHT), y=rib_center_y, z=PLATE_THICKNESS + origin_lift)
s3d.join(base, rib)
s3d.hole(base, CLEARANCE_DIAMETER, on=s3d.Frame((0, rib_center_y, origin_lift)))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET, z=origin_lift))
reinforcement = s3d.at(s3d.box("reinforcement", reinforcement_length, REINF_THICKNESS, PLATE_THICKNESS / 2), z=0)
s3d.join(base, reinforcement)
slot = s3d.at(s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), y=rib_center_y, z=PLATE_THICKNESS + RIB_HEIGHT - SLOT_DEPTH + origin_lift)
s3d.cut(base, slot)
pocket = s3d.at(s3d.box("pocket tool", rib_pocket_width, rib_pocket_depth, rib_pocket_width), y=rib_center_y - RIB_WIDTH / 2 + rib_pocket_depth / 2, z=PLATE_THICKNESS + RIB_HEIGHT / 2 - rib_pocket_width / 2 + origin_lift)
s3d.cut(base, pocket)