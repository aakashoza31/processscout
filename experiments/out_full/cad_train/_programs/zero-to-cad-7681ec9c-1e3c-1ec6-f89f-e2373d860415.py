import sand3d as s3d

RAIL_LENGTH = 100
RAIL_WIDTH = 30
RAIL_HEIGHT = 15
WALL_THICKNESS = 2
RIB_HEIGHT = 6
RIB_WIDTH = 5
RIB_THICKNESS = 2
RIB_SPACING = 12
CLEARANCE_HOLE_DIA = 5
CLEARANCE_HOLE_SPACING = 25
CHAMFER_DIST = 0.1
SLOT_LENGTH = 30
SLOT_WIDTH = 8
SLOT_OFFSET = 10

rail = s3d.box("rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
cavity = s3d.at(s3d.box("cavity", RAIL_WIDTH - 2 * WALL_THICKNESS, RAIL_HEIGHT - 2 * WALL_THICKNESS, RAIL_LENGTH), z=WALL_THICKNESS)
s3d.cut(rail, cavity)
rib_frames = [s3d.Frame((0, 0, 0)), s3d.Frame((0, 0, 12)), s3d.Frame((0, 0, 24)), s3d.Frame((0, 0, 36)), s3d.Frame((0, 0, 48)), s3d.Frame((0, 0, 60)), s3d.Frame((0, 0, 72)), s3d.Frame((0, 0, 84)), s3d.Frame((0, 0, 96))]
ribs_right = s3d.at(s3d.box("right rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=RAIL_WIDTH / 2 + RIB_THICKNESS / 2, z=RIB_HEIGHT / 2, on=rib_frames)
ribs_left = s3d.at(s3d.box("left rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=-RAIL_WIDTH / 2 - RIB_THICKNESS / 2, z=RIB_HEIGHT / 2, on=rib_frames)
s3d.join(rail, ribs_right, ribs_left)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, WALL_THICKNESS * 3), x=-RAIL_WIDTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2, z=RAIL_LENGTH - WALL_THICKNESS)
s3d.cut(rail, slot)
s3d.chamfer(rail, CHAMFER_DIST, angle=30)
hole_frames = [s3d.Frame((0, 0, 0), normal=(0, 1, 0)), s3d.Frame((0, 0, 25), normal=(0, 1, 0)), s3d.Frame((0, 0, 50), normal=(0, 1, 0)), s3d.Frame((0, 0, 75), normal=(0, 1, 0)), s3d.Frame((0, 0, 100), normal=(0, 1, 0))]
s3d.hole(rail, CLEARANCE_HOLE_DIA, depth=RAIL_HEIGHT + 4, on=hole_frames)