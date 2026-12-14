import sand3d as s3d
PLATE_SIDE = 120.0
BASE_THICKNESS = 3.0
POCKET_BORDER = 3.0
POCKET_SIDE = PLATE_SIDE - 2 * POCKET_BORDER
POCKET_DEPTH = 1.5
RIB_HEIGHT = POCKET_DEPTH
RIB_WIDTH = 6.0
RIB_END = PLATE_SIDE / 2 - POCKET_BORDER
RIB_START = 8.0
CORNER_OUTER = 22.0
CORNER_INNER = 15.0
CORNER_OFFSET = PLATE_SIDE / 2 - 11.0
CENTER_BOSS_SIDE = 20.0
CENTER_RECESS_SIDE = 16.0
CENTER_HOLE_DIAMETER = 12.0
BAR_WIDTH = 1.5
plate = s3d.box("plate", PLATE_SIDE, PLATE_SIDE, BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_SIDE, POCKET_SIDE), depth=POCKET_DEPTH, on=plate.face("top"))
ribs = s3d.extrude("raised ribs", s3d.rect(RIB_END-RIB_START, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(ribs, x=(RIB_START+RIB_END)/2, z=BASE_THICKNESS-POCKET_DEPTH)
ribs = s3d.at(ribs, on=s3d.ring(4, 0))
s3d.join(plate, ribs)
diagonal_length = RIB_END - CENTER_BOSS_SIDE/2
braces = s3d.extrude("diagonal braces", s3d.rect(diagonal_length, BAR_WIDTH), RIB_HEIGHT)
braces = s3d.at(braces, x=(CENTER_BOSS_SIDE/2+RIB_END)/2, z=BASE_THICKNESS-POCKET_DEPTH)
braces = s3d.at(braces, on=s3d.ring(4, 0, start=45))
s3d.join(plate, braces)
boss = s3d.extrude("center boss", s3d.rect(CENTER_BOSS_SIDE, CENTER_BOSS_SIDE), RIB_HEIGHT)
boss = s3d.at(boss, z=BASE_THICKNESS-POCKET_DEPTH)
s3d.join(plate, boss)
corner = s3d.extrude("corner pads", s3d.rect(CORNER_OUTER, CORNER_OUTER), RIB_HEIGHT)
corner = s3d.at(corner, z=BASE_THICKNESS-POCKET_DEPTH)
corner = s3d.at(corner, on=s3d.grid(2, 2, 2*CORNER_OFFSET, 2*CORNER_OFFSET))
s3d.join(plate, corner)
corner_length = 27.0
corner_bars = s3d.extrude("corner diagonal bars", s3d.rect(corner_length, BAR_WIDTH), RIB_HEIGHT)
corner_bars = s3d.at(corner_bars, z=BASE_THICKNESS-POCKET_DEPTH)
bar1 = s3d.at(corner_bars, rz=45)
bar1 = s3d.at(bar1, on=s3d.grid(2, 2, PLATE_SIDE-38.0, PLATE_SIDE-38.0))
other = s3d.extrude("other corner diagonal bars", s3d.rect(corner_length, BAR_WIDTH), RIB_HEIGHT)
other = s3d.at(other, z=BASE_THICKNESS-POCKET_DEPTH, rz=-45)
bar2 = s3d.at(other, on=s3d.grid(2, 2, PLATE_SIDE-38.0, PLATE_SIDE-38.0))
s3d.join(plate, bar1, bar2)
s3d.pocket(plate, s3d.rect(CORNER_INNER, CORNER_INNER), depth=RIB_HEIGHT, on=s3d.grid(2, 2, 2*CORNER_OFFSET, 2*CORNER_OFFSET).move(z=BASE_THICKNESS))
s3d.pocket(plate, s3d.rect(CENTER_RECESS_SIDE, CENTER_RECESS_SIDE), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, CENTER_HOLE_DIAMETER, depth=BASE_THICKNESS+2)