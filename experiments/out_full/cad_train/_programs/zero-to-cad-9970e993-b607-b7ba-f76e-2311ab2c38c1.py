import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 40.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 8.0
CLEARANCE_DIAMETER = 10.0
FASTENER_HOLE_DIAMETER = 5.0
FASTENER_HOLE_SPACING = 50.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 12.0
CHAMFER_SIZE = 1.0

cap = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, angle=20.0)
cavity = s3d.at(s3d.cylinder("Interior cavity", CAP_OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.hole(cap, CLEARANCE_DIAMETER)
s3d.hole(cap, FASTENER_HOLE_DIAMETER, on=s3d.grid(2, 1, FASTENER_HOLE_SPACING))
pocket = s3d.at(s3d.box("Rectangular pocket", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH + 2 * WALL_THICKNESS), z=CAP_HEIGHT - POCKET_DEPTH - WALL_THICKNESS / 2)
s3d.cut(cap, pocket)
rib_z = CAP_HEIGHT - RIB_HEIGHT
rib_y = s3d.at(s3d.box("Rib", POCKET_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=POCKET_LENGTH / 2 + RIB_OFFSET, z=rib_z)
rib_y_other = s3d.at(s3d.copy(s3d.box("Rib", POCKET_WIDTH, RIB_WIDTH, RIB_HEIGHT)), y=-(POCKET_LENGTH / 2 + RIB_OFFSET), z=rib_z)
rib_x = s3d.at(s3d.box("Rib", RIB_WIDTH, POCKET_LENGTH, RIB_HEIGHT), x=POCKET_WIDTH / 2 + RIB_OFFSET, z=rib_z)
rib_x_other = s3d.at(s3d.box("Rib", RIB_WIDTH, POCKET_LENGTH, RIB_HEIGHT), x=-(POCKET_WIDTH / 2 + RIB_OFFSET), z=rib_z)
s3d.join(cap, rib_y, rib_y_other, rib_x, rib_x_other)