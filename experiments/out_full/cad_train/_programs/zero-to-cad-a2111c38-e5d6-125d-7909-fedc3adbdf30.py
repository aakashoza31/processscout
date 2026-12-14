import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 3.0
BOTTOM_THICKNESS = 5.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = 4.0
SLOT_CENTER_Y = 10.0
MOUNT_HOLE_DIAMETER = 4.0
INNER_BOSS_REDUCTION = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 30.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
boss_radius = inner_radius - INNER_BOSS_REDUCTION
outer_total_height = CAP_HEIGHT + BOTTOM_THICKNESS
mount_hole_radius = outer_radius - WALL_THICKNESS * 2
rib_center_radius = outer_radius - WALL_THICKNESS / 2

cap = s3d.cylinder("cap", CAP_OUTER_DIAMETER, outer_total_height)
cavity = s3d.cylinder("inner cavity", inner_radius * 2, CAP_HEIGHT)
s3d.cut(cap, cavity)
slot = s3d.box("slot tool", SLOT_WIDTH, WALL_THICKNESS, SLOT_DEPTH + FILLET_RADIUS)
slot = s3d.at(slot, y=SLOT_CENTER_Y, z=outer_total_height - (SLOT_DEPTH + FILLET_RADIUS) / 2)
s3d.soften(slot, FILLET_RADIUS)
s3d.cut(cap, slot)
s3d.hole(cap, MOUNT_HOLE_DIAMETER, depth=outer_total_height + BOTTOM_THICKNESS, on=s3d.ring(4, mount_hole_radius).move(z=outer_total_height))
boss = s3d.at(s3d.cylinder("central boss", boss_radius * 2, CAP_HEIGHT / 2), z=outer_total_height)
s3d.join(cap, boss)

def rib(rotation):
    piece = s3d.box("exterior rib", RIB_HEIGHT, RIB_THICKNESS, RIB_HEIGHT)
    return s3d.at(piece, x=rib_center_radius, z=CAP_HEIGHT / 2, rz=rotation)

s3d.join(cap, rib(0), rib(120), rib(240))
s3d.chamfer(cap, FILLET_RADIUS, angle=30)