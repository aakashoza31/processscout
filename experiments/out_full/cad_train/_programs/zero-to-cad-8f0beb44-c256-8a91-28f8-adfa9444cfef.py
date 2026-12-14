import sand3d as s3d
PULLEY_RADIUS = 30.0
HUB_RADIUS = 12.0
HUB_HEIGHT = 10.0
GEAR_TOOTH_DEPTH = 2.0
TOOTH_COUNT = 24
FILLET_RADIUS = 0.8
BORE_DIAMETER = 4.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_PITCH = 18.0
SET_SCREW_DIA = 2.0
SET_SCREW_DEPTH = 5.0
RIB_THICKNESS = 2.0
BOOLEAN_EXTRA_DEPTH = HUB_HEIGHT + 2 * FILLET_RADIUS

base = s3d.extrude("Pulley", s3d.circle(2 * PULLEY_RADIUS), HUB_HEIGHT)
s3d.hole(base, 2 * HUB_RADIUS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
recess = s3d.extrude("Tooth recess", s3d.circle(2 * (PULLEY_RADIUS + FILLET_RADIUS)), BOOLEAN_EXTRA_DEPTH)
core = s3d.extrude("Tooth recess core", s3d.circle(2 * (PULLEY_RADIUS - GEAR_TOOTH_DEPTH)), BOOLEAN_EXTRA_DEPTH)
s3d.cut(recess, core)
s3d.cut(base, recess)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_PITCH))
rib = s3d.extrude("Reinforcing rib", s3d.circle(2 * HUB_RADIUS), HUB_HEIGHT)
s3d.hole(rib, 2 * (HUB_RADIUS - RIB_THICKNESS))
s3d.join(base, rib)
