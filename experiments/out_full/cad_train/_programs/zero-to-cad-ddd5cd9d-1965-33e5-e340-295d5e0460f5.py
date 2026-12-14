import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 12.0
SIDE_RIB_WIDTH = 8.0
SIDE_RIB_HEIGHT = 6.0
HOLE_RADIUS = 3.0
HOLE_COUNT = 18
HOLE_MARGIN = 10.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 1.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 6.0
COUNTERBORE_RADIUS = 4.0
COUNTERBORE_DEPTH = 3.0
POCKET_DEPTH = 4.0
POCKET_MARGIN = 5.0

hole_spacing = (PLATE_LENGTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1)
side_offset = RIB_WIDTH / 2 + SIDE_RIB_WIDTH / 2 + 2.0
mid_index = HOLE_COUNT // 2
mid_y = -PLATE_LENGTH / 2 + HOLE_MARGIN + mid_index * hole_spacing
boss_y = PLATE_LENGTH / 2 - BOSS_RADIUS - 5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
center_rib = s3d.at(s3d.box("Center rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
side_ribs = s3d.at(s3d.box("Side rib", SIDE_RIB_WIDTH, PLATE_LENGTH, SIDE_RIB_HEIGHT), on=[s3d.Frame((-side_offset, 0, PLATE_THICKNESS)), s3d.Frame((side_offset, 0, PLATE_THICKNESS))])
s3d.join(plate, center_rib, side_ribs)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(1, HOLE_COUNT, 0, hole_spacing).move(y=-PLATE_LENGTH / 2 + HOLE_MARGIN))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), y=boss_y, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, boss)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH - 2 * POCKET_MARGIN, PLATE_LENGTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("bottom"))