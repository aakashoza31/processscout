import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 50.0
FRAME_DEPTH = 20.0
FRAME_WALL = 4.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
RIB_THICKNESS = 3.0

INNER_WIDTH = FRAME_WIDTH - 2 * FRAME_WALL
INNER_HEIGHT = FRAME_HEIGHT - 2 * FRAME_WALL
INNER_DEPTH = FRAME_DEPTH - FRAME_WALL
TAB_CENTER_X = FRAME_WIDTH / 2
HOLE_Z = FRAME_WALL

base = s3d.at(s3d.box("frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_DEPTH), x=-TAB_WIDTH / 2)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=5.73)
inner = s3d.at(s3d.box("cavity", INNER_WIDTH, INNER_HEIGHT, INNER_DEPTH), x=-TAB_WIDTH / 2, z=FRAME_WALL)
s3d.cut(base, inner)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, FRAME_DEPTH), x=TAB_CENTER_X)
s3d.fillet(tab, FILLET_RADIUS)
s3d.join(base, tab)
holes = s3d.ring(2, HOLE_SPACING / 2, start=0, angle=180, on=s3d.Frame(origin=(-TAB_WIDTH / 2, -FRAME_HEIGHT / 2, HOLE_Z), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(base, HOLE_DIAMETER, on=holes, depth=FRAME_WALL)
rib = s3d.at(s3d.box("rib", INNER_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=-TAB_WIDTH / 2, z=FRAME_DEPTH)
s3d.join(base, rib)