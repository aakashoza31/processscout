import sand3d as s3d
OUTER_DIAMETER = 80
CLAMP_LENGTH = 60
WALL_THICKNESS = 4
INNER_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS
RIB_THICKNESS = 3
RIB_HEIGHT = CLAMP_LENGTH * 0.6
RIB_SPACING = 12
MOUNT_CHAMFER = 2
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_SPACING = 30
SLOT_WIDTH = OUTER_DIAMETER * 0.5
body = s3d.at(s3d.cylinder("Clamp", OUTER_DIAMETER, CLAMP_LENGTH), z=42)
s3d.cut(body, s3d.at(s3d.cylinder("Cavity", INNER_RADIUS * 2, CLAMP_LENGTH - WALL_THICKNESS * 2), z=46))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, CLAMP_LENGTH, WALL_THICKNESS * 4), x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, z=38)
s3d.cut(body, slot)
s3d.chamfer(body, MOUNT_CHAMFER, edges="top bottom", angle=30)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
def rib(z):
    return s3d.at(s3d.box("Interior rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=INNER_RADIUS + RIB_THICKNESS / 2, z=z)
s3d.join(body, rib(0), rib(12), rib(24))