import sand3d as s3d

ROD_LENGTH = 80.0
ROD_DIAMETER = 12.0
FILLET_RADIUS = 0.5
CLEARANCE_HOLE_DIAMETER = 6.0
HOLE_OFFSET_FROM_TOP = 15.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 4.0
RIB_WIDTH = 2.0
RIB_DEPTH = 4.0
RIB_SPACING = 10.0
CHAMFER_SIZE = 0.6
BOSS_RADIUS = 2.0
BOSS_HEIGHT = 5.0
POCKET_WIDTH = 6.0
POCKET_HEIGHT = 3.0
POCKET_DEPTH = 4.0
POCKET_OFFSET_Z = 20.0

body = s3d.extrude("rod", s3d.poly([(-6,-6),(-4,-6),(-4,-2),(4,-2),(4,-6),(6,-6),(6,6),(-6,6)]), ROD_LENGTH)
body = s3d.at(body, y=-0.5, z=2)
s3d.fillet(body, FILLET_RADIUS, edges="side")
rib = s3d.box("rib", ROD_DIAMETER / 2, RIB_WIDTH, RIB_DEPTH)
rib_frames = s3d.along(s3d.spline([(0, 0, 2), (0, 0, ROD_LENGTH + 2)]), count=9)
ribs = s3d.at(rib, x=ROD_DIAMETER / 4, y=ROD_DIAMETER / 2 - 0.5, z=-RIB_DEPTH / 2, on=rib_frames)
body = s3d.join(body, ribs)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), y=-0.5, z=ROD_LENGTH + 3.5)
body = s3d.join(body, boss)
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), y=-0.5, z=POCKET_OFFSET_Z + 2)
body = s3d.cut(body, pocket)
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=ROD_LENGTH + ROD_DIAMETER, on=s3d.Frame((0, -0.5, ROD_LENGTH - HOLE_OFFSET_FROM_TOP + 2)))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")