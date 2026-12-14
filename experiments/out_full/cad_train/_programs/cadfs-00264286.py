import sand3d as s3d

STRAP_WIDTH = 25.4
STRAP_LENGTH = 127.0
END_OFFSET = 14.2
END_RADIUS = 19.05
BOSS_RADIUS = 12.7
BASE_THICKNESS = 5.08
BOSS_HEIGHT = 5.08

plate = s3d.extrude("Plate", s3d.rect(STRAP_WIDTH, STRAP_LENGTH), BASE_THICKNESS)
ends = s3d.at(s3d.cylinder("PlateEnds", 2 * END_RADIUS, BASE_THICKNESS), on=s3d.Frame((0, -STRAP_LENGTH / 2 - END_OFFSET, 0)))
end2 = s3d.at(s3d.copy(ends), y=STRAP_LENGTH + 2 * END_OFFSET)
s3d.join(plate, ends, end2)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), on=s3d.Frame((0, -STRAP_LENGTH / 2 - END_OFFSET, BASE_THICKNESS)))
boss2 = s3d.at(s3d.copy(boss), y=STRAP_LENGTH + 2 * END_OFFSET)
s3d.join(plate, boss, boss2)