import sand3d as s3d

OVERALL_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
INNER_LIP_THICKNESS = 2.0
INNER_LIP_HEIGHT = 3.0
POCKET_DIAMETER = 40.0
POCKET_DEPTH = 8.0
OUTER_FILLET_RADIUS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_COUNT = 4

INNER_CAVITY_DIAMETER = OVERALL_DIAMETER - 2 * WALL_THICKNESS
LIP_DIAMETER = INNER_CAVITY_DIAMETER - 2 * INNER_LIP_THICKNESS
RADIAL_OFFSET = OVERALL_DIAMETER / 2 - WALL_THICKNESS - RIB_WIDTH / 2

cap = s3d.cylinder("cap", OVERALL_DIAMETER, CAP_HEIGHT)
cavity_tool = s3d.at(s3d.cylinder("cavity tool", INNER_CAVITY_DIAMETER, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity_tool)
lip = s3d.at(s3d.cylinder("lip", LIP_DIAMETER, INNER_LIP_HEIGHT), z=CAP_HEIGHT - INNER_LIP_HEIGHT)
s3d.join(cap, lip)
pocket_tool = s3d.at(s3d.cylinder("pocket tool", POCKET_DIAMETER, CAP_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, pocket_tool)

def rib(angle):
    piece = s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
    return s3d.at(piece, x=RADIAL_OFFSET, z=(CAP_HEIGHT - RIB_HEIGHT) / 2, rz=angle)

ribs = [rib(0), rib(90), rib(180), rib(270)]
s3d.join(cap, ribs)
s3d.chamfer(cap, OUTER_FILLET_RADIUS, edges="top")